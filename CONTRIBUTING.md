# Contributing Benchmarks

Pull requests adding reproducible **RTX 3090 / Ampere (`sm_86`)** measurements, engine updates, or negative results are welcome.

## Measurement Rules

1. **Include raw outputs.** Commit sanitized `.txt` / `.jsonl` probe logs under `results/<topic>/`. Never submit cherry-picked single numbers without raw logs.
2. **State exact conditions.** Every entry must record:
   - GPU count, VRAM used, and clock policy (**stock `0 MHz` must stay strictly separated from any memory/core OC**).
   - Exact engine version or commit hash, CUDA runtime, and launch flags / env vars.
   - Weight file & quantization, drafter type/quant, KV cache quant, context size, concurrency (`-np` / `--concurrency`), and `reasoning_effort` / `enable_thinking`.
   - Counting method (HTTP end-to-end `wall_tps` vs engine-reported `decode_tps`).
3. **Log negative results too.** Crashes, silent CPU fallbacks, P2P failures, and contaminated runs belong in `docs/negative-results.md` so others do not repeat the same trap.
4. **Zero secrets or private infrastructure.** Strip local IPs, usernames, home/model mount paths, tokens, and internal hostnames before committing.

## Before Opening a PR

Run the repo validator (same check enforced by `.github/workflows/verify.yml`):

```bash
python3 scripts/verify_data.py
```

Required output:

- `SCHEMA=OK`
- `SVGS=13` (if you modify charts, re-run `scripts/make-charts.py` and `scripts/render-previews.py` so `docs/assets/` stays mirrored)
- `PNG=1200x640`
- `LEAK_SCAN ... HITS=0`

If you update `benchmarks/results.json`, keep both `README.md` and `README.ru.md` consistent with the new verified values.
