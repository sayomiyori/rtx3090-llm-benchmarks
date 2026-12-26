# Hy4.1-Flash (220B-A12B + 63.5B Engram) Curated Raw Logs (Dec 25–26, 2026)

Curated sanitized FULL probe outputs for **Hy4.1-Flash** on **3× RTX 3090 (24 GiB, `sm_86`, 3×32 GiB BAR1 P2P)**:
- `basalt_ampere_v011_FULL_ram/` — `Basalt-Ampere v0.11.0-ampere.2` (`INT4-Q4_K` `143.9 GiB`): `65.3` short `off`, `173.8 @8` (`180.3` sweep), `1,924 / 61.0` @81.8K, `9/9` agent serial (`431.4 s`) & `p4` (`269.0 s`, `89.8 tok/s`), `154/164 (93.9 %)` HumanEval `off`.
- `maya_s_FULL_tp3_p1_q8/` — `Project Maya v1.2.40` `Maya-S` (`IQ2_S` + `DFly2.1`, `q8` KV, 100% VRAM): **`112.5`** short `off`, **`96.3` dec @81.8K**, `109.1` B-tree (`True`), `153/164 (93.3 %)` HumanEval `off` (`176.0 s`).
- `maya_m_FULL_ls3_p8_rq4/` — `Project Maya v1.2.40` `Maya-M` (`IQ3_XXS`, 57% VRAM): `48.1` short `off`, **`7/7` panel (`off`/`high`)**, `--parallel 8` `server_error` on `agent_p4` & `HumanEval`.
- `xylo_llama_b13683/` — `llama.cpp b13683` (`IQ3_XXS`): `36.0` short `off`, `139.7 @8`, `620 / 22.6` @81.8K.

Complete 16-directory sweep archive (including `direct` vs `ram`, `Maya-S` `rq4`/`nodraft`/`tp2` crash, `RustingStrata v1.8.9`, and `llamAmpere v0.9.3`) lives in [`3x3090-moe-flash-lab/results/hy41_dec26/`](https://github.com/sayomiyori/3x3090-moe-flash-lab/tree/main/results/hy41_dec26).
