"""Generate both v2 profiles from the same foundation and ordered rule modules."""
from pathlib import Path
import sys

from ruleslib import parse_config

ROOT = Path(__file__).resolve().parents[1] / "shadowrocket"
CORE = ROOT / "modules" / "v2"
GROUPS = ("Apple = select,PROXY,DIRECT", "GitHub = select,PROXY,DIRECT")


def render(name: str, modules: list[Path]) -> str:
    base = parse_config(ROOT / "base/base.conf")
    lines = [
        f"#!name=Shadowrocket Rules RU 2 — {name}",
        "#!desc=FINAL PROXY · " + ("Add v2 modules to select services" if name == "Custom"
                                  else "All v2 core modules included"),
        "#!author=Sergey Nazarov", "#!updated=2026-12-31",
        "", "[General]", *(x.text for x in base.sections["General"]),
        "", "[Proxy Group]", *GROUPS, "", "[Rule]",
    ]
    # Shadowrocket gives enabled modules precedence over profile rules.
    # Apple repeats the portal exception so it precedes the apple.com suffix.
    seen = set()
    for path in [*modules, ROOT / "base/base.conf"]:
        rules = parse_config(path).sections["Rule"]
        lines += ["", f"# Source: {path.relative_to(ROOT).as_posix()}"]
        for rule in rules:
            if rule.text not in seen:
                lines.append(rule.text)
                seen.add(rule.text)
    lines += ["", "FINAL,PROXY", "", "[Host]", *(x.text for x in base.sections["Host"])]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    output = Path(sys.argv[1])
    core = sorted(CORE.glob("*.conf"))
    if not core:
        raise SystemExit("Missing v2 core modules")
    for profile, modules in [("Custom", []), ("Standard", core)]:
        (output / f"{profile.lower()}.conf").write_text(render(profile, modules), encoding="utf-8")
