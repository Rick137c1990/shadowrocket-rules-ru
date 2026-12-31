# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2026-12-31

- Added Standard and Custom with the same Apple and GitHub selectors and FINAL,PROXY.
- Split routing into 19 core modules. Added an explicit TDM exception and placed GeoIP last among modules.
- Added ordered assembly tests, migration checks and bilingual setup guides.
- Retained all four legacy profile URLs and original defaults. URL rewrites and QUIC blocking are excluded from v2.

## [1.0.0] - 2026-08-05

### Added

- Independently switchable routing modules for Russian and international services.
- Generated Minimal, Advanced, and Full profiles.
- Human-readable module catalog and custom-rule guides in English and Russian.
- Illustrated Shadowrocket installation guide in English and Russian.
- Deterministic profile generator and generated-file synchronization check.
- Strict configuration validator, semantic rule linter, and unit tests.
- GitHub Actions workflows for validation and optional DNS health reporting.
- Technical architecture documentation in English and Russian.

### Changed

- Normalized repository paths and filenames to Unix-style lowercase kebab-case.
- Kept modules self-contained while deduplicating exact rules in generated profiles.

### Security

- Added prominent notices that the project contains no proxy credentials or
  services and that users are responsible for configuration and legal compliance.

[1.0.0]: https://github.com/Rick137c1990/shadowrocket-rules-ru/releases/tag/v1.0.0
