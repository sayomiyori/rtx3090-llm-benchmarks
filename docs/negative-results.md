# Negative Results & Measurement Traps

Publishing what broke saves more engineering hours than publishing only peak numbers.

| # | Trap / Experiment | What Happened | Resolution / Takeaway |
|---:|---|---|---|
| 1 | `llama-server` b13413 missing CUDA 13 libs | Silently fell back to CPU at **9.7 tok/s** | Export CUDA 13 runtime path; abort if VRAM < 4 GiB |
| 2 | `llama-server -np 8` without `-kvu` | Split 128K into 8×16K slots; HTTP 400 on 80K `realdepth` | Always pass `-kvu` for unified KV pool |
| 3 | `llama-server -sm tensor` (Glimmer 1.5) | Crashed at startup on both `Q8_0` and `IQ4_XS` (2 GPUs) | Only `-sm layer` works in b13413 |
| 4 | `ngram-mod` drafter on `short_code` | Printed **363.7 tok/s** (100 % accept) by memorizing repeated prompt | Discarded from all tables |
| 5 | `realdepth_probe.py` TTFT bug | Triggered only on `delta.content`, ignoring `reasoning_content` (inflated no-drafter Glimmer to 185 tok/s) | Fixed to trigger on first `content` OR `reasoning_content` delta; re-ran all probes |
| 6 | `humaneval_probe.py --max-tokens 1024` | Truncated reasoning: Glimmer `high` dropped to 46 %, Qwen4 `low` to 150/164 | Re-ran all authoritative tables at `--max-tokens 16384` |
| 7 | `maya-ds4` buffered `content` | With `low`/`high`, `content` bursts after reasoning: `short_code` prints **312**, `panel` **619K**, `needle` **79K** | Report `batch[1]`, `club_probe`, `realdepth`, `agg_wall_tps`, or `enable_thinking=false` (**97.0** honest) |
| 8 | `DS4_YOCO_CONE=1` on 102K prompt | Prefill `1,880` vs `1,886` tok/s baseline | Zero gain at 102K |
| 9 | `DS4` 3×3090 `tp2` | Failed to start (`3` GPUs cannot split into `tp=2`) | Use `tp2` on 2 GPUs (`MAYA_DS4_TP_GGUF_UNEVEN=1`), or test `DS4_TP_UNEVEN_HEADS=1` on `tp3` |
| 10 | `GLM` `panel` 3/7 | `json`/`code` wrap fences and leak `<\|user\|>`; `tool` adds prose; `catalog` refuses to hallucinate | Needs post-processing / stop-token config |
| 11 | `DS4` `btree` (`out=16384`) | Exhausted 16K tokens with `0` classes (`compiles=True` is misleading) | Flagged explicitly; not a complete B-tree |
| 12 | `Qwen4` `int8` KV at 1M | Crashed in `qsa_indexer.cu:1409` | Switch to **`seal2` KV** (`974K–1,021K`, 2/2 needles) |
| 13 | GPU 0 live conflict (DS4 3×3090) | Two 19:06–19:15 UTC runs collided with another agent service on GPU 0 | Discarded completely; remaining DS4 & `Maya-S24` runs used GPUs `[1,2]` cleanly |
| 14 | Third-party `1,039 tok/s` Qwen4 claim | Did not reproduce on its own `c1json` harness (`553.9` max copy-heavy, `205–217` tool/free) | Marked unverifiable |
| 15 | Meta `Muse-Glimmer-1.5-30B-INT4` | HTTP 403 regional restriction on Hugging Face | Not bypassed; unmeasured |
