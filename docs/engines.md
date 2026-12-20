# Engines & Tuning Reference

Six inference engines were built and benchmarked on `sm_86` (RTX 3090).

| Engine | Version / Build | Best Model(s) | Winning Flags / Env Vars |
|---|---|---|---|
| **`seppia`** | `main d1d7b4f` (CUDA 13.5) / 0.6.x | Qwen4-35B-A3B (1×3090) | `DFlash2`, `--kv seal2` (512K–1M) or `int8` (262K), `--drafter hybrid --suffix-corpus` for edits |
| **`QEngine`** | `2.2.0` (`ad5e020`) | Qwen4-35B-A3B (1×–3×3090) | `TP2`/`TP3` + BAR1 P2P (`734.6` solo); `--replicas 3` (`4,037.5` @48 stock / `4,441.0` OC) |
| **`Project Maya`** | `v1.2.32` (`maya`, `maya-ds4`, `maya-vision`) | GLM-5.3-Flash, DeepSeek-V4.1-Flash-1214 | GLM: `MAYA_GLM_PCIE_SHARE=0.25 --prefill 32768`; DS4: `MAYA_DS4_TP_GGUF_UNEVEN=1 --tp 2`, `--dspark on` (solo) vs `--dspark none` (@8) |
| **`llama.cpp`** | `b13413` (`b8d32bd4f`, CUDA 13.2) | Muse Glimmer 1.5 30B | `-ngl 99 -fa on -c 131072 -ctk q8_0 -ctv q8_0 -np 8 -kvu --spec-type draft-dflash2 --spec-draft-n-max 16` |
| **`Strata`** | `ead3842` | Qwen4 `IQ3_XXS` | `403.1` B-tree, `487K` needle; superseded by `seppia` / `QEngine` |
| **`vLLM`** | `0.34.0` (`W4A16-FP8PLE`) | Qwen4 PP2/TP2 | `1,697.4` @24 (8K); KV caps at 487K (no 1M) |

## Build Notes

- **`maya-ds4` (`sm_86`, `DS4_CUDA_PEER_AR=1`):** Compiled with CUDA 12.8 `nvcc`. If `nvtx3/nvToolsExt.h` is missing in the CUDA 12.8 toolkit, point `CPATH`/`CPLUS_INCLUDE_PATH` at an `nvtx3` include directory (e.g. from CUDA 13 Python wheels).
- **Port conflict tip:** Run Maya with `--port 8091` if `:8080` is occupied.
- **`llama-server` b13413:** Ensure CUDA 13 runtime libraries are on `LD_LIBRARY_PATH`, otherwise it falls back to CPU silently.
