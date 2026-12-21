# Changelog

All notable benchmark refreshes, engine additions, and repository changes are tracked here. Every headline metric links to sanitized raw probe output under `results/`.

## 2026-12-21

- **Extended 1× RTX 3090 models (`docs/new-models-dec21.md`, `results/new-models-dec21/`):**
  - **`Inkling 2 Mini`** (`UD-Q4_K_XL` + `dspark n_max=3`, `128K q8_0`): **162/164 (98.8 %) HE `low`** (`224.2` wall, ties 748B DeepSeek on one 3090), `117.0 RU / 146.0 EN` honest decode, `9/9` agent (`15.5s`, `0.11` repairs), `6/7` panel, `0/10` refusals. Caught `short_code.py` TTFT inflation on `n_max=8` and `n_max=4` acceptance cliff (`87.5 tok/s`).
  - **`Qwen3.8-27B`** (`UD-Q5_K_M` + embedded `draft-mtp`, `64K q8_0`): **160/164 (97.6 %) HE `off`** (`289.0` wall), `103.0` honest decode (`91.1 %` MTP accept), `82.7 / 227.5 / 299.3` batch, `5/7` panel, `0/10` refusals.
  - **`NemoChonk-Nano-95B-A7B-Preview`** (`chonk.cpp v1.2.2`, `Q8_0-MXFP4` + `MTP-2`, `16K q8_0`): **102.8 RU / 95.6 EN** (**1.77×** vs `llama.cpp b13559` `54.0`), **`7/7` panel** (`10.53s`), `0/10` refusals, `156/164 (95.1 %)` HE `low`.
  - **`Qwen3.8-Flash-Next`** (`UD-IQ4_XS`, `b13559` `--n-cpu-moe 35 -lm none`, `128K q8_0`): **159/164 (97.0 %) HE `off`** (`1,432s`), `76.3` (`78.6` @64K) `short_code`, `44.4 / 77.3 / 95.3` batch, `6/7` panel, `0/10` refusals, `9/9` agent (`34.4s`).
- **GitHub Actions CI (`verify.yml`):** Automated schema check (`benchmarks/results.json`), SVG mirror parity (`assets/` <-> `docs/assets/`), `social-preview.png` dimension check (`1200x640`), and regex leak scan on every push to `main` and pull request.
- **Documentation:** Added `CONTRIBUTING.md` with reproducibility requirements for RTX 3090 (`sm_86`) benchmark PRs and CI status badges in `README.md` / `README.ru.md`.
- **New Dec 2026 engines (`results/new-engines-dec21/`):**
  - **`qwen4_fast v0.4.1`** (`UD-IQ4_XS` `.q4iq`, `hybrid`, `262K int8`, 1× RTX 3090 stock): new 1× Qwen4 `HumanEval off` wall record (**155/164 = 94.5 %, `666.5` agg wall / `981.8` mean decode** in `50.3 s`), `club` `wall_tps` **308.3/505.2** (T=0.6) & **299.5/510.7** (T=0), `batch 1/4/8` **564.9/563.8/564.2** (1-slot serialized, 0 errors), `btree` **466.8** (`compiles=True`), `realdepth @104,056` **5,096 / 280.8**, `agent_loop serial` `low` **9/9, 6.0 s/task**.
  - **`glimmer-turbo`** (`dflash-BF16`, CUDA 12.8 `sm_86`, 1× RTX 3090 stock): new Glimmer 1.5 1× records across every probe — tree `N=32` (`-np 1`) **404.9 avg / 426.9 warm** `short_code` (**7.3×** vs `55.5` no-drafter), **301.9** `btree`, **90.8/171.2** & **97.7/154.1** `club`, **1,233 / 92.1** @90,909 (+39% vs `b13559`), **9/9, 6.8 s/task** agent; `df2` (`-np 8 -kvu`) **207.0 / 365.7 / 375.4** `batch 1/4/8`.
- **Visuals & dataset:** Updated `benchmarks/results.json`, regenerated all 13 SVGs and `social-preview.png` (`1200x640`), updated `llms.txt`, `docs/index.html`, `docs/engines.md`, and `docs/negative-results.md` (items 20–22).

## 2026-12-20

- **Engine refresh (`results/engine-refresh-dec20/`):** Benchmarked `seppia v0.8.2` (`10,407` prefill @104K, `791.9 @8` `seal2` fix), `QEngine v2.5.0` (1× `B` **680.7 / 697.1 warm**, `1,198.2 @8`, `1,655.5 @32`; noted `TP2` `[1,2]` P2P host-staged fallback), `llama.cpp b13559` (Glimmer **381.5** solo, **372.0 @8**), and `llamAmpere v0.9.1.2` (Qwen4 **375.5** / **360.8** B-tree; Glimmer **367.0 @8**, **1,343** prefill @91K).
- **Stage 32 sync:** Updated Qwen4 3× RTX 3090 fleet records to `QEngine 2.4.0` **`915.9` TP3 B P2P** and **`4,729.0 @48` stock** (`--replicas 3`).

## 2026-12-19

- **Initial launch:** Published `rtx3090-llm-benchmarks` flagship hub comparing **Qwen4-35B-A3B**, **Muse Glimmer 1.5 30B**, **GLM-5.3-Flash (321B-A18B)**, and **DeepSeek-V4.1-Flash-1214 (748B)** across 1×–3× RTX 3090 with 13 SVG charts, interactive GitHub Pages dashboard, `benchmarks/results.json`, and `llms.txt`.
