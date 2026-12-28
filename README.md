# Infrastructure assurance

[Equal counts, different files · regression guide](CONTRIBUTING.md) · [All 10 demos](https://github.com/Vivekp088/Vivekp088/blob/main/docs/case-studies.md)

[**Illustrated case study**](docs/case-study/README.md) · [Open demo](https://vivekp088.github.io/apps/assurance/)

## Repository layout

- `assurance/` — Python implementation.
- `tests/` — Python regression tests.
- `web/` — existing browser experience.
- Root Python launchers preserve the documented CLI commands.


[Run Restore Check](https://vivekp088.github.io/apps/assurance/) · [Python verifier](assurance/restore.py)

A folder can have the right file count while containing the wrong files. This exercise compares relative paths and SHA-256 digests, then separates changed files from missing and unexpected ones.

## Try a recovery drill

1. Open practice data. The two sets have three files each, with only one match. Filter each exception type.
2. Clear the practice workspace. Save a JSON backup from [Sample Tracking](https://vivekp088.github.io/apps/samples/). Select it under Original files. Download the trusted baseline and keep it separate.
3. Select the recovered file with the same name. Repeat with a modified throwaway copy. Export the comparison CSV. Use folder actions when paths are nested.
4. The browser accepts a JSON manifest from verify.py and can save one for Python. Names are case sensitive. Each picker replaces one side. Use up to 4,000 files, 32 MiB each and 256 MiB total per selection. Clear history when switching exercises. The browser stores paths and hashes locally.

A matching baseline only establishes a byte comparison. Confirm that the restored application actually opens its records and use a baseline you trust.

Open `web/index.html` to try the standalone browser tool. Run `node --test web/test.cjs` to exercise its data model.

Three independent checks for an endpoint, a restored directory and an AWS network plan. Use the fixtures first. No AWS deployment or account is needed.

## Storage health · PowerShell 7

Run `./Health.ps1 -Fixture ./drives.json` and `./Test-Health.ps1`. Expect Low, OK, Unknown. A disk at 14.999% must still trigger a warning at a 15% threshold. Zero capacity or missing counters need investigation. Without the fixture the script reads local filesystem drive counters and emits JSON. Set `-MinimumFree 20` to adjust the threshold. No host names or file contents are collected.

## Restore drill · Python 3.12

```sh
python verify.py baseline original baseline.json
python verify.py verify restored baseline.json
python -m unittest -v
```

Supply two local, quiescent directories. Keep the JSON outside both and protect it separately. The baseline refuses to overwrite files. The verifier hashes streams by relative path, rejects links and reports missing, added and changed files independently. Exit 0 means match, 1 indicates drift and 2 indicates an input error. Use forward slashes for portable relative paths. Duplicate keys, drive prefixes, backslashes and dot segments are rejected before comparison. Tests build temporary directories, modify files and check each category. This checks file contents only. Permissions, empty directories, signatures and application recovery need separate checks.

## Network plan · Terraform 1.10

Run `terraform -chdir=cloud init -backend=false` to download the provider, then `terraform -chdir=cloud test` to run a mock plan. The fixtures check two distinct /24 ranges inside a /16 and disable automatic public IPv4 assignment. No internet gateway, running instances or credentials are required. The subnets share the VPC local route. Separate address ranges alone do not enforce access policy. Do not apply this training configuration to a real account.
