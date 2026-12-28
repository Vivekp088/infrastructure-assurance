# Restore Check

[Open the demo](https://vivekp088.github.io/apps/assurance/) · [Source revision](https://github.com/Vivekp088/infrastructure-assurance/tree/0e5263ff83acd8fe752825020eacfc1af89e4156) · [Verification file](https://github.com/Vivekp088/infrastructure-assurance/blob/0e5263ff83acd8fe752825020eacfc1af89e4156/web/test.cjs)

## Can two backup inventories contain the same number of files and still disagree?

A count alone misses substitutions. Comparing paths and digests distinguishes missing, changed and unexpected files.

![Restore Check application, captured on 28 December 2026](screen.jpg)

## How it works

```mermaid
flowchart LR
  N0["Trusted manifest"] --> N1["Match file paths"] --> N2["Compare digests"] --> N3["Classify differences"]
```

## Reproduce the observation

Open practice data. Compare the baseline and restore counts before expanding each flagged difference.

The captured manifests both contain three records, yet three differences require review. Examine the path and digest for each discrepancy.

## Scope and limitations

A manifest comparison cannot prove that an application will boot or that a database is internally consistent.

The screenshot records the public demo on 28 December 2026. The linked checks cover the source revision. The hosted demo may change independently.

## Build evidence

- [CodeQL](https://github.com/Vivekp088/infrastructure-assurance/actions/runs/51236645993) · success
- [Browser model](https://github.com/Vivekp088/infrastructure-assurance/actions/runs/51236645888) · success
- [Regression checks](https://github.com/Vivekp088/infrastructure-assurance/actions/runs/51236645948) · success
