# Building profiles 2.0

The shared foundation in `shadowrocket/base/base.conf` also feeds legacy builds. For v2 changes edit `shadowrocket/modules/v2/` and `scripts/build_v2.py`. Only core Rule modules belong here. File names define installation order.

Custom includes general settings, local exceptions, Apple and GitHub selectors, FINAL,PROXY and Host. Standard prepends the ordered module rules to Custom and keeps the first occurrence of each exact rule. Apple repeats the portal exception before its broad suffix. GeoIP comes last among modules.

Run the commands below. The independent assembly test compares ordered rules and all sections. On iPhone compare TDM, MTS, Apple and GitHub log entries across both profiles, including both selector positions. The tests do not emulate the iOS network engine.

```bash
./scripts/build-configs.sh
python3 -m unittest discover -s tests -v
./scripts/validate-configs.sh
git diff --check
```
