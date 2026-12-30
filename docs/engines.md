# Engines & Tuning Reference

Twelve+ inference engines and variants were built and benchmarked on `sm_86` (RTX 3090).

| Engine | Version / Build | Best Model(s) | Winning Flags / Env Vars |
|---|---|---|---|
| **`seppia`** | `d1d7b4f` (`cu135`) / `v0.8.2` (`ddf065c`, `cu134`) / `v0.8.5` / `v0.8.6-pre` / `v0.8.7` / `main v0.8.8` / **`PR #713`** (`2329333d`, `cu135`) | Qwen4-35B-A3B (1×3090) | **`PR #713`** holds 1× solo **`693.5`** (`320 W` GPU 0, `689.3` `1M`, `298.9` `T=0.6` prose) &amp; **`509.8`** 4-stream JSON-schema (`--max-batch 4`); `v0.8.2` holds `10,407` prefill @104K; `v0.8.5` hits **`1,330.4 @8`** `int8` &amp; **`155/164 HE` in `41.1 s`**; `v0.8.6-pre` hits **`1,255.2 @4` `seal2`** |
| **`QEngine`** | `2.2.0` / `2.4.0` (`b6e103c`) / `2.5.0` (`2cfbac7`) | Qwen4-35B-A3B (1×–3×3090) | `2.5.0` 1× `B`: **`680.7` (`697.1` warm)**, `1,198.2 @8`, `1,655.5 @32`; `2.4.0`: **`915.9` TP3 B P2P**, **`4,729.0 @48` stock** (`--replicas 3`) |
| **`Basalt-Ampere`** | `v0.11.0-ampere.2` (`dunkman/Basalt-Ampere`) | Hy4.1-Flash `INT4-Q4_K` (3×3090) | `--ple-io ram --gpu-mode peer --kv fp8`: `65.3` solo, **`173.8` (`180.3` sweep) `@8`**, `1,924 / 61.0` @81.8K, **`9/9` agent serial &amp; `p4` (`89.8`)**, **`154/164` HE `off`** |
| **`Project Maya`** | `v1.2.32`–`v1.2.40` (`maya`, `maya-ds4`, `maya-hy4`, `maya-vision`) | GLM-5.3-Flash, DeepSeek-V4.1-Flash-1214, Hy4.1-Flash | GLM: `MAYA_GLM_PCIE_SHARE=0.25 --prefill 32768`; DS4 3× TP3 BAR1 P2P: `DS4_TP_UNEVEN_HEADS=1 DS4_AR_P2P=1` (**157.9** solo / **154.5–182.2 @8**); Hy4.1 `Maya-S` `IQ2_S` + `DFly2.1` `--tp 3 --parallel 1 --kv q8` (**112.5** solo, **96.3** @81.8K) |
| **`NInfer-all`** | `2026-12-22.2` / `2026-12-24.5` | DeepSeek-V4.1-Flash-1214 (3×3090 TP3) | WaveCut `IQ2_XXS` + `Engram IQ4_NL`: **120.4** short `off`, **172.0 @8** (`2026-12-24.5`), **162/164 HE `low`**, **7/7** panel |
| **`llama.cpp`** | `b13413` / `b13559` / `b13598` / `b13683` | Muse Glimmer 1.5 30B, Gemma 4, DS4.1 GGUF | Glimmer `b13559`: **`381.5` solo**, **`372.0 @8`** (`-np 8 -kvu --spec-type draft-dflash2 --spec-draft-n-max 16`); DS4.1 `b13683` fit profile: `58.1 tok/s` |
| **`llamAmpere`** | `v0.9.0.5` / **`v0.9.1.2`** (`cuda12`) | Qwen4 (`sjkvarn4`), Glimmer 1.5 | Qwen4: `375.5` (`384.4` warm), `360.8` B-tree; Glimmer: **`367.0 @8`**, **`1,343` prefill @91K** |
| **`qwen4_fast`** | `v0.4.1` (`qwen4_fast_iq`) | Qwen4-35B-A3B (1×3090) | Pack GGUF via `tools/pack_gguf_iq.py`; `--track ud_iq4_xs --mode hybrid --max-seq 262144 --kv int8` (`666.5` HE `off` wall, `510.7` `club` code) |
| **`glimmer-turbo`** | patched `llama.cpp` (`e922afc6e`) | Muse Glimmer 1.5 30B (1×3090) | Build on CUDA 12.8 (`sm_86`) + `nvml.h`; requires **BF16 drafter** (`SPEC_TREE_N=32 SPEC_TREE_GROW=0.01,0.5,0.8` `-np 1` → **`404.9` solo, `92.1` @91K**, `-np 8 -kvu` → **`207 / 365.7 / 375.4`**) |
| **`chonk.cpp`** | `v1.2.2` (`sm_86` CUDA 12.8 prebuilt) | NemoChonk-Nano-95B-A7B (1×3090 + RAM) | `scripts/run_chonk.sh -m ...Q8_0-MXFP4.gguf -md mtp-...gguf --vram-tier 24GB` (`-ub 4096`: `95.6/102.8`, **`1,607` prefill**, **`7/7` panel**; `-ub 512`: **`99.4/107.6`** 16K, **`134.9 @8`** w/ `-c 32768 -np 4`, prefill drops to `455`) |
| **`Project Maya (maya-ik2)`** | `v0.1.27` (`sm_86` CUDA 12.8) | Inkling 2 Mini (1×3090) | Omit `--parallel` + pinned 384M `dspark` (`2ec78510…`) + `IK2_DRAFT_VOCAB` + `IK2_WARM` (`IK2_KV=fp8`): **`302.0 EN / 210.7 RU`** (**2.07×** vs `b13559`), **`452.7` btree**, **`2,140 / 115.8`** @107.7K; `--parallel 4` disables DSpark (`116.7`, `179.9 @8`) |
| **`Strata`** | `feat/looped-qwen4exp` (`0.1.70`, `sm_86` CUDA 12.8) | Qwen3.8-Flash-Next `UD-IQ4_XS` (1×3090 + RAM) | Lightweight `iq_pack.py --compat-bf16` (1.4 GiB, zero 88G copy) + `--ple-io ram --kv int8` + **`DFlash2` `q4_0-selq4`** (`339.7M`, `conf=0.80`): **`168.2 EN / 178.6 RU`** (**2.30×** vs `b13559`), **`3,652 / 109.1`** @104K (**10.4×** prefill!), **`9/9` agent `65.1s`**, `157/164` HE (`269.7s`) |
| **`Strata`** | `ead3842` | Qwen4 `IQ3_XXS` | `403.1` B-tree, `487K` needle; superseded by `seppia` / `QEngine` / `qwen4_fast` |
| **`vLLM`** | `0.34.0` (`W4A16-FP8PLE`) | Qwen4 PP2/TP2 | `1,697.4` @24 (8K); KV caps at 487K (no 1M) |

## Additional Dec 21 Model Notes

- **Gemma 4 26B-A4B-it (`UD-Q4_K_XL`, `llama.cpp b13559`):** Fits `128K q8_0` (`-np 8 -kvu`, **`19.9 GiB`**) with external **`-md mtp-gemma-4-26B-A4B-it.gguf -ngld 99 --spec-draft-n-max 8`** (**284.9 EN / 298.0 RU**, **`282.5 / 643.1 / 791.2`** batch, **`162/164 = 98.8 %` HE in `82.8 s`**!). Use `chat_template_kwargs: {"enable_thinking": false}` for true `rlen=0`.
- **Inkling 2 Mini (`UD-Q4_K_XL`):** Best speed on **`maya-ik2`** (**302.0 EN / 210.7 RU**, `452.7` btree, requires pinned 384M `dspark` SHA `2ec78510…` & `IK2_DRAFT_VOCAB`); best HE accuracy on **`b13559` `q8_0`** (`--spec-type draft-dspark -ngld 99 --spec-draft-n-max 3`, **`162/164 = 98.8 %`**, `low`). On `b13559`, `n_max=4` falls to `87.5 tok/s` and `reasoning_effort: "none"` triggers verbose thinking (`1.93×` tokens).
- **Qwen3.8-27B (`UD-Q5_K_M`):** Fits `64K q8_0` (`-np 8 -kvu`, `22.8 GiB`) with embedded **`--spec-type draft-mtp`** (**91.1 % accept**, **103.0 tok/s**, **160/164 = 97.6 % HE** at `289.0` wall). `128K` OOMs on 24 GiB.
- **Qwen3.8-Flash-Next (`UD-IQ4_XS`):** Best engine is **`Strata feat/looped-qwen4exp + DFlash2`** (`168.2/178.6`, **`3,652`** prefill @104K, `157/164` HE in `269.7 s`). Fallback `llama.cpp b13559`: pin `per_layer_token_embd.weight=CPU`, `--n-cpu-moe 35 --load-mode none` (`128K q8_0`, `77.7 tok/s`, **159/164 HE** in `1,432 s`). Leave `-t` unset.

## Build Notes

- **`maya-ds4` (`sm_86`, `DS4_CUDA_PEER_AR=1`):** Compiled with CUDA 12.8 `nvcc`. If `nvtx3/nvToolsExt.h` is missing in the CUDA 12.8 toolkit, point `CPATH`/`CPLUS_INCLUDE_PATH` at an `nvtx3` include directory (e.g. from CUDA 13 Python wheels).
- **Port conflict tip:** Run Maya with `--port 8091` if `:8080` is occupied.
- **`llama-server` b13413 / b13559:** Ensure CUDA 13 runtime libraries are on `LD_LIBRARY_PATH` (on `b13559`, `cudart-llama-b13559-bin-ubuntu-cuda-13.5-x64` extracts into a sibling directory — include both dirs), otherwise it falls back to CPU silently.
