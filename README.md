# Shadowrocket Rules RU 2.0

[English](README.md) | [Русский](README.ru.md)

[![Validate rules](https://github.com/Rick137c1990/shadowrocket-rules-ru/actions/workflows/validate.yml/badge.svg)](https://github.com/Rick137c1990/shadowrocket-rules-ru/actions/workflows/validate.yml)

## Choose one profile

| Profile · direct link | Use |
|---|---|
| [**Standard**](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/builds/standard.conf) | Ready to use. All 19 core modules included. Russian services go direct. Unmatched traffic uses the proxy. |
| [**Custom**](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/builds/custom.conf) | Build your own with the [module catalog](docs/modules.md). Until you add rules, even Russian sites default to the proxy. |

1. Add your own working server to Shadowrocket. This project provides routing rules only.
2. Copy one profile link above. Open **Config → +**, paste the link, download and select **Use Config**.
3. Set global routing to **Config**. Add the desired modules only for Custom.
4. Check the proxy log. In Standard, expect DIRECT for `web.tdm.mos.ru` and the GitHub policy for `api.github.com`.

Both profiles use `FINAL,PROXY`. Choose PROXY or DIRECT independently in the Apple and GitHub groups. Custom requires modules 41 and 42 respectively to use these selectors. The Wi-Fi check at `captive.apple.com` stays direct.

## Moving from 1.x

Existing Minimal, Advanced, Full and Full Plus links remain available. Minimal retains `FINAL,DIRECT`. Switching from Minimal changes unmatched traffic to PROXY. Version 2.0 omits URL rewrites and QUIC blocking.

Keep your current profile and record your enabled modules. Disable 1.x modules before switching, especially 41 and 42. Import the new profile separately. To roll back, disable v2 modules, select the previous profile and restore its enabled modules.

[Illustrated setup](docs/instructions.md) · [Modules](docs/modules.md) · [Personal rules](docs/manual.md) · [Build guide](docs/architecture.md) · [Changes](CHANGELOG.md)

> ### Shadowrocket on the App Store
>
> **Rule-based proxy utility** by Shadow Launch Technology Limited<br>
> Available for Apple platforms. A separate purchase may be required; availability
> and price depend on your App Store region.<br>
> [**View Shadowrocket in the App Store →**](https://apps.apple.com/app/shadowrocket/id932747118)
>
> Shadowrocket is a third-party application and is not affiliated with this project.

## Development checks

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
./scripts/build-configs.sh
./scripts/validate-configs.sh
git diff --exit-code
```

GitHub Actions runs these checks on every push and pull request. A separate
weekly workflow creates a best-effort DNS health report without blocking normal
development.

## Important notice

- You are responsible for your proxy, device configuration, security, and
  compliance with applicable laws and service terms.
- Service availability and domain infrastructure can change without notice.
- A successful DNS check does not mean that a service is accessible from a
  particular network or country.
- These rules do not guarantee anonymity or protection from DNS, WebRTC, IP, or
  application-level leaks.
- Test banking, government, authentication, calling, and payment applications
  before relying on a profile permanently.
- Review third-party configurations before importing them into Shadowrocket.

Use the project at your own risk.

## License

[MIT](LICENSE)
