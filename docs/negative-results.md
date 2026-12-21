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
| 16 | `seppia v0.8.2` (`cu134`) solo decode | `int8` `short_code` dropped **`691.2 → 475.1`** (`474.5` with `--max-batch 1`; `seal2` `465.0` vs `680.0`) | Keep `d1d7b4f` for peak solo decode; use `v0.8.2` for **10,407 prefill @104K (+35 %)** & fixed `seal2 512K @8` (`791.9`, 0 err) |
| 17 | `llama.cpp b13559` sibling `cudart` dir | `cudart-llama-b13559-bin-ubuntu-cuda-13.5-x64` extracts beside `llama-b13559/`; omitting it triggered silent CPU fallback (caught by VRAM `> 4 GiB` guard) | Pass both dirs on `LD_LIBRARY_PATH`; then hits **381.5 solo / 372.0 @8** |
| 18 | `QEngine v2.5.0 TP2` on GPUs `[1,2]` | `[comm] P2P data check FAILED` (27/27 corrupt: `0→1` SM load, `1→0` SM store, `1→0` CE) → safe fallback to `pinned host memory` (`676.9` solo / `2,065.5 @32`), and `realdepth` 80K hung in `pp_prefill` (9 min at 100 % util) | Stage 32 `QEngine 2.4.0` passed P2P check on `[0,1,2]` (33 ms); root cause (`v2.5.0` regression vs `GPU 1↔2` link) not isolated without disturbing live GPU 0/2 |
| 19 | `QEngine 2.5.0` `realdepth128k` (171K) | Hit prefix cache on first 104K from the preceding `realdepth` run (`17,055–17,199 tok/s` warm) | Report **cold 104K** (`8,337 B` / `9,315 A-KF`) for honest comparison |
| 20 | `qwen4_fast v0.4.1` prebuilt with raw GGUF | Rejected raw GGUF (`Invalid .q4iq header`; direct loader came after v0.4.1) | Run `tools/pack_gguf_iq.py` once (23 s, byte-exact `.q4iq`); hits **666.5 HE `off` wall** |
| 21 | `glimmer-turbo` with `Q8_0` DFlash2 drafter | Crashed at startup (`GGML_ASSERT(prev->type == GGML_TYPE_BF16 && next->type == GGML_TYPE_BF16)` in `ggml_dflash2_lattice`) | Use Unsloth `dflash-Muse-Glimmer-1.5-30B-BF16.gguf` (5.2 GiB); then hits **404.9 solo / 375.4 @8 / 92.1 @91K** |
| 22 | `glimmer-turbo` build on server `cuda13` / missing `nvml.h` | `cuda13` had mismatched `cccl` headers; `cuda128-full` lacked `nvml.h` (`developer.download.nvidia.com` returned 403) | Fetch `cuda-nvml-dev-12.8.90` from conda-forge and compile on clean CUDA 12.8 (`sm_86`) |
| 23 | `Inkling 2 Mini` `short_code.py` TTFT bug & `dspark n_max` cliff | `short_code.py` printed bogus **625.8 tok/s** for `dspark n_max=8` (skipped `reasoning_content`); server `timings` showed `173/870` (19.9 %, `65.0–88.9 tok/s`). `n_max=4` fell to **87.5 tok/s** (`32.9 %`); `p_min=0.5` disabled drafting (`0/0`); `reasoning_effort: "off"` returned HTTP 500 | Discarded `n8`/`n16` `short_code` files; use **`dspark n_max=3`** (**146.0 EN / 117.0 RU**, 81.1 % accept) and `reasoning_effort: "low"\|"none"` |
| 24 | `Qwen3.8-27B` `UD-Q5_K_M` at `128K` | Failed to allocate compute buffers at `128K q8_0` on 24 GiB RTX 3090 | Use **`64K q8_0`** (`22.8 GiB`) + embedded **`--spec-type draft-mtp`** (**103.0 tok/s**, 91.1 % accept, **160/164 HE**) |
| 25 | `Qwen3.8-Flash-Next` (`UD-IQ4_XS`) `--n-cpu-moe 32`, `draft-mtp`, `-t 32` | `nc=32` OOM'd allocating KV; GGUF lacks embedded MTP layers; explicit `-t 32` dropped decode `78.6 → 73.2 tok/s` (`-t 16` → `65.1`) | Use **`--n-cpu-moe 35 --load-mode none`** (`128K q8_0`, `77.7 tok/s`, **159/164 HE**) and leave `-t` unset |
