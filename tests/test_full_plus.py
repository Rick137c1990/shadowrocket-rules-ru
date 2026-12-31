from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "shadowrocket"


def route(text, host):
    for line in text.splitlines():
        if line.startswith(("DOMAIN,", "DOMAIN-SUFFIX,")):
            kind, domain, action = line.split(",")
            if host == domain or (kind == "DOMAIN-SUFFIX" and host.endswith("." + domain)):
                return action
    return None


class ServiceRouting(unittest.TestCase):
    def test_service_isolation(self):
        plus = (ROOT / "builds/full_plus.conf").read_text()
        for name, group in [("41-apple.conf", "Apple"), ("42-github.conf", "GitHub")]:
            self.assertEqual(plus.count(f"{group} = select,PROXY,DIRECT"), 1)
            module = (ROOT / "modules" / name).read_text()
            for line in module.splitlines():
                if not line.startswith("DOMAIN-SUFFIX,"):
                    continue
                _, domain, policy = line.split(",")
                self.assertEqual(policy, "PROXY")
                self.assertEqual(route(plus, domain), group)
                for other in (ROOT / "modules").glob("*.conf"):
                    if other.name != name:
                        self.assertIsNone(route(other.read_text(), domain), domain)
        self.assertEqual(route(plus, "captive.apple.com"), "DIRECT")
        self.assertEqual(route(plus, "apps.apple.com"), "Apple")
        self.assertEqual(route(plus, "raw.githubusercontent.com"), "GitHub")
        for profile in ("minimal", "advanced", "full"):
            text = (ROOT / f"builds/{profile}.conf").read_text()
            self.assertNotIn("[Proxy Group]", text)
            for host in ("github.com", "apps.apple.com", "ghcr.io", "icloud.com"):
                self.assertIsNone(route(text, host))

    def test_direct(self):
        for path in [ROOT / "modules/20-russian-services.conf", *(ROOT / "builds").glob("*.conf")]:
            if path.name == "custom.conf":
                continue  # Bare v2 foundation is covered by test_profiles_v2.
            text = path.read_text()
            for host in ("login.mts.ru", "lk.mts.ru", "lk.ssl.mts.ru", "yota.ru",
                         "t2.ru", "beeline.ru", "megafon.ru", "dentol.ru",
                         "www.mosdent.com", "ds-spb.com", "zub.ru"):
                self.assertEqual(route(text, host), "DIRECT", (path, host))
            self.assertIsNone(route(text, "notmts.ru.example.com"))
            self.assertIsNone(route(text, "identity.example.org"))
