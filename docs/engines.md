# Engines & Tuning Reference

Six inference engines were built and benchmarked on `sm_86` (RTX 3090).

| Engine | Version / Build | Best Model(s) | Winning Flags / Env Vars |
|---|---|---|---|
| **`seppia`** | `main d1d7b4f` (CUDA 13.5) / `v0.8.2` (`cu134`) | Qwen4-35B-A3B (1×3090) | `DFlash2`, `--kv seal2` (512K–1M, `v0.8.2` fixes `@8`: `791.9 tok/s`) or `int8` (`10,407` prefill @104K); `d1d7b4f` holds solo `691.2` |
| **`QEngine`** | `2.2.0` / `2.4.0` (`b6e103c`) / `2.5.0` (`2cfbac7`) | Qwen4-35B-A3B (1×–3×3090) | `2.5.0` 1× `B`: **`680.7` (`697.1` warm)**, `1,198.2 @8`, `1,655.5 @32`; `2.4.0`: **`915.9` TP3 B P2P**, **`4,729.0 @48` stock** (`--replicas 3`) |
| **`Project Maya`** | `v1.2.32` (`maya`, `maya-ds4`, `maya-vision`) | GLM-5.3-Flash, DeepSeek-V4.1-Flash-1214 | GLM: `MAYA_GLM_PCIE_SHARE=0.25 --prefill 32768`; DS4: `MAYA_DS4_TP_GGUF_UNEVEN=1 --tp 2`, `--dspark on` (solo) vs `--dspark none` (@8) |
| **`llama.cpp`** | `b13413` (`cu132`) & **`b13559`** (`cu135`) | Muse Glimmer 1.5 30B | `b13559`: **`381.5` solo**, **`372.0 @8`**, `-ngl 99 -fa on -c 131072 -ctk q8_0 -ctv q8_0 -np 8 -kvu --spec-type draft-dflash2 --spec-draft-n-max 16` |
| **`llamAmpere`** | `v0.9.0.5` / **`v0.9.1.2`** (`cuda12`) | Qwen4 (`sjkvarn4`), Glimmer 1.5 | Qwen4: `375.5` (`384.4` warm), `360.8` B-tree; Glimmer: **`367.0 @8`**, **`1,343` prefill @91K** |
| **`qwen4_fast`** | `v0.4.1` (`qwen4_fast_iq`) | Qwen4-35B-A3B (1×3090) | Pack GGUF via `tools/pack_gguf_iq.py`; `--track ud_iq4_xs --mode hybrid --max-seq 262144 --kv int8` (`666.5` HE `off` wall, `510.7` `club` code) |
| **`glimmer-turbo`** | patched `llama.cpp` (`e922afc6e`) | Muse Glimmer 1.5 30B (1×3090) | Build on CUDA 12.8 (`sm_86`) + `nvml.h`; requires **BF16 drafter** (`SPEC_TREE_N=32 SPEC_TREE_GROW=0.01,0.5,0.8` `-np 1` → **`404.9` solo, `92.1` @91K**, `-np 8 -kvu` → **`207 / 365.7 / 375.4`**) |
| **`chonk.cpp`** | `v1.2.2` (`sm_86` CUDA 12.8 prebuilt) | NemoChonk-Nano-95B-A7B (1×3090 + RAM) | `scripts/run_chonk.sh -m ...Q8_0-MXFP4.gguf -md mtp-...gguf --vram-tier 24GB` (`--moe-cache-fit`, `MTP-2`, **95.6–102.8 tok/s**, **1.77×** vs `b13559` `54.0`, **`7/7` panel**) |
| **`Strata`** | `ead3842` | Qwen4 `IQ3_XXS` | `403.1` B-tree, `487K` needle; superseded by `seppia` / `QEngine` / `qwen4_fast` |
| **`vLLM`** | `0.34.0` (`W4A16-FP8PLE`) | Qwen4 PP2/TP2 | `1,697.4` @24 (8K); KV caps at 487K (no 1M) |

## Additional Dec 21 Model Notes (`llama.cpp b13559`)

- **Inkling 2 Mini (`UD-Q4_K_XL`):** Use `--spec-type draft-dspark -md dspark-Inkling-2-Mini-Q8_0.gguf -ngld 99 --spec-draft-n-max 3` (**146.0 EN / 117.0 RU** honest decode, **162/164 = 98.8 % HE**). `n_max=4` falls off a cliff to `87.5 tok/s` (`32.9 %` accept); `--spec-draft-p-min 0.5` disables drafting (`0/0`). Use `reasoning_effort: "low"|"none"` (`"off"` returns HTTP 500).
- **Qwen3.8-27B (`UD-Q5_K_M`):** Fits `64K q8_0` (`-np 8 -kvu`, `22.8 GiB`) with embedded **`--spec-type draft-mtp`** (**91.1 % accept**, **103.0 tok/s**, **160/164 = 97.6 % HE** at `289.0` wall). `128K` OOMs on 24 GiB.
- **Qwen3.8-Flash-Next (`UD-IQ4_XS`):** Pin `per_layer_token_embd.weight=CPU`, set `--n-cpu-moe 35 --load-mode none` for `128K q8_0` (`77.7 tok/s`, **159/164 = 97.0 % HE**). Leave `-t` unset (forcing `-t 32` drops speed to `73.2 tok/s`).

## Build Notes

- **`maya-ds4` (`sm_86`, `DS4_CUDA_PEER_AR=1`):** Compiled with CUDA 12.8 `nvcc`. If `nvtx3/nvToolsExt.h` is missing in the CUDA 12.8 toolkit, point `CPATH`/`CPLUS_INCLUDE_PATH` at an `nvtx3` include directory (e.g. from CUDA 13 Python wheels).
- **Port conflict tip:** Run Maya with `--port 8091` if `:8080` is occupied.
- **`llama-server` b13413 / b13559:** Ensure CUDA 13 runtime libraries are on `LD_LIBRARY_PATH` (on `b13559`, `cudart-llama-b13559-bin-ubuntu-cuda-13.5-x64` extracts into a sibling directory — include both dirs), otherwise it falls back to CPU silently.
