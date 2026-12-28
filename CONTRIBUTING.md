# Contributing to Restore Check

[Setup](README.md) · [Browser checks](web/test.cjs) · [Security](.github/SECURITY.md) · [Illustrated case study](docs/case-study/README.md)

## Equal counts, different files

Load both practice manifests and record the two counts before looking at paths.

**Expected result** — Both manifests contain three records. The sample still has three discrepancies. Compare path identity first, then compare digests for matching paths.

**Regression to try** — Change one byte without changing the path. Repeat with identical bytes under a different path. Keep the two observations separate.

## Reproduce the checks

Run from the repository root after following the setup in the README.

```sh
node --test web/test.cjs
```

On December 28, 2026, at [40d2d35](https://github.com/Vivekp088/infrastructure-assurance/tree/40d2d35ce481f09f7d12771c68be53f34f89fc1e), Node 24.24.0 passed 6 checks with no skips in the browser model suite.

Use temporary files and synthetic paths. Never restore over the baseline.

## Submit a change

Include the smallest synthetic input that demonstrates the problem, the expected and actual outcomes, and a regression test. Record the runtime version and any skipped checks. For UI changes, include a keyboard walkthrough and check the narrow layout. Identify the tested commit separately from the public demo, which may be pinned to an earlier revision.
