"""Test the user installation path independently of the profile generator."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "shadowrocket"
BUILDS = ROOT / "builds"
MODULES = sorted((ROOT / "modules/v2").glob("*.conf"))


def sections(path):
    data = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("["):
            current = data[line] = []
        else:
            current.append(line)
    return data


def route(rules, host, ru_ip=False):
    for line in rules:
        kind, value, *rest = line.split(",")
        if kind == "FINAL":
            return value
        if kind == "GEOIP" and value == "RU" and ru_ip:
            return rest[0]
        if kind == "DOMAIN" and host == value:
            return rest[0]
        if kind == "DOMAIN-SUFFIX" and (host == value or host.endswith("." + value)):
            return rest[0]


class ProfilesV2(unittest.TestCase):
    def setUp(self):
        self.standard = sections(BUILDS / "standard.conf")
        self.custom = sections(BUILDS / "custom.conf")
        self.core = [line for p in MODULES for line in sections(p)["[Rule]"]]

    def test_manual_assembly_in_priority_order(self):
        self.assertEqual(MODULES[-1].name, "99-geo-ru.conf")
        self.assertEqual(len(self.core), len(set(self.core)))
        self.assertEqual(set(self.core) & set(self.custom["[Rule]"]), {"DOMAIN,captive.apple.com,DIRECT"})
        assembled = self.custom.copy()
        assembled["[Rule]"] = list(dict.fromkeys(self.core + self.custom["[Rule]"]))
        self.assertEqual(assembled, self.standard)
        self.assertEqual(set(assembled), {"[Rule]", "[Host]", "[General]", "[Proxy Group]"})
        self.assertEqual(assembled["[Rule]"][-1], "FINAL,PROXY")
        self.assertEqual(assembled["[Proxy Group]"], [
            "Apple = select,PROXY,DIRECT", "GitHub = select,PROXY,DIRECT"])

    def test_route_examples(self):
        for host in ("web.tdm.mos.ru", "api.tdm.mos.ru", "lk.mts.ru", "vtb.com",
                     "sbp.ru", "mosdent.com", "shop.example.ru", "captive.apple.com"):
            self.assertEqual(route(self.standard["[Rule]"], host), "DIRECT", host)
        for host, group in [("apps.apple.com", "Apple"), ("icloud.com", "Apple"),
                            ("api.github.com", "GitHub"), ("raw.githubusercontent.com", "GitHub")]:
            self.assertEqual(route(self.standard["[Rule]"], host, ru_ip=True), group)
            self.assertEqual(route(self.custom["[Rule]"], host), "PROXY")
        self.assertEqual(route(self.custom["[Rule]"], "web.tdm.mos.ru"), "PROXY")
        self.assertEqual(route(self.standard["[Rule]"], "example.org"), "PROXY")
        self.assertEqual(route(self.standard["[Rule]"], "example.org", ru_ip=True), "DIRECT")
        self.assertEqual(route(self.standard["[Rule]"], "github.com.example.ru"), "DIRECT")

    def test_legacy_defaults_and_migration(self):
        for name in ("minimal", "advanced", "full", "full_plus"):
            rules = sections(BUILDS / (name + ".conf"))["[Rule]"]
            self.assertEqual(rules[-1], "FINAL,DIRECT" if name == "minimal" else "FINAL,PROXY")
        # No 1.x routing exception may silently disappear during migration.
        self.assertFalse(set(rules) - set(self.standard["[Rule]"]))

    def test_no_service_rules_in_custom(self):
        base = sections(ROOT / "base/base.conf")
        self.assertEqual(self.custom["[Rule]"], base["[Rule]"] + ["FINAL,PROXY"])
        self.assertEqual(self.custom["[General]"], base["[General]"])
        self.assertEqual(self.custom["[Host]"], base["[Host]"])
