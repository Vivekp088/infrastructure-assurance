# Infrastructure assurance

Three independent checks for an endpoint, a restored directory and an AWS network plan. Use the fixtures first. No AWS deployment or account is needed.

## Storage health · PowerShell 7

Run `./Health.ps1 -Fixture ./drives.json` and `./Test-Health.ps1`. Expect Low, OK, Unknown. A disk at 14.999% must still trigger a warning at a 15% threshold. Zero capacity or missing counters need investigation. Without the fixture the script reads local filesystem drive counters and emits JSON. Set `-MinimumFree 20` to adjust the threshold. No host names or file contents are collected.

## Restore drill · Python 3.12

```sh
python verify.py baseline original baseline.json
python verify.py verify restored baseline.json
python -m unittest -v
```

Supply two local, quiescent directories. Keep the JSON outside both and protect it separately. The baseline refuses to overwrite files. The verifier hashes streams by relative path, rejects links and reports missing, added and changed files independently. Exit 0 means match, 1 indicates drift and 2 indicates an input error. Tests build temporary directories, modify files and check each category. This checks file contents only. Permissions, empty directories, signatures and application recovery need separate checks.

## Network plan · Terraform 1.10

Run `terraform -chdir=cloud init -backend=false` to download the provider, then `terraform -chdir=cloud test` to run a mock plan. The fixtures check two distinct /24 ranges inside a /16 and disable automatic public IPv4 assignment. No internet gateway, running instances or credentials are required. The subnets share the VPC local route. Separate address ranges alone do not enforce access policy. Do not apply this training configuration to a real account.
