# Versioned benchmark results

## Original 0.1.0 baseline

The [0.1.0 report](baseline-0.1.0.json) measures the upstream code at `688cc15f84334929575683ed25eef35427834a24` against dataset 1.0.0. It was run with Python 3.12.10 on Windows using the English fallback pipeline. The JSON records dependency and adapter versions, the core source digest, the dataset digest, per-case metrics, and error details. Two runs in that environment produced identical report bytes.

| Origin and split | Full inputs | Strict precision | Strict recall | Relaxed precision | Relaxed recall |
| --- | ---: | ---: | ---: | ---: | ---: |
| Synthetic development | 47/48 | 21/27 | 21/38 | 24/27 | 24/38 |
| Synthetic held-out | 39/40 | 13/20 | 13/31 | 17/20 | 17/31 |
| Natural development | 9/9 | 1/1 | 1/9 | 1/1 | 1/9 |
| Natural held-out | 13/13 | 0/1 | 0/13 | 1/1 | 1/13 |

- The unsupported ledger and the malformed PDF remain in the coverage counts. The ledger's payment claim is a recall miss.
- Three of 18 negative controls produced unsupported transport or receipt claims from email headers.
- The lease case merged two distinct labeled referents into one cluster. Three of four labeled mentions mapped, with two false merges across two mapped distinct-referent pairs.
- All 242 emitted evidence spans passed the structural check. Independent semantic-support review and end-to-end studies were outside this run.

The broad natural event labels include actions outside the original extractor vocabulary. With only one proposed event in each natural split, the natural precision values have little comparative value. Labels are proposed, and both splits are visible in the repository.

To reproduce the numbers, run the scorer beside a checkout of the recorded core revision with the dependencies shown in the report. Keep the benchmark directory with the chosen corpus version. Install the checked-out core into the test environment and execute the scorer from the repository root.

~~~console
python -m benchmarks.scorer --output benchmark-result.json
~~~
