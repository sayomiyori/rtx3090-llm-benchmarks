# Changelog

All notable benchmark refreshes, engine additions, and repository changes are tracked here. Every headline metric links to sanitized raw probe output under `results/`.

## 2026-12-24

- **Three-GPU llama.cpp retest.** The corrected b13598 profile reached 29.6 tok/s on short code. b13683 reached 58.1 tok/s, 87.7 tok/s at eight streams and 7/7 panel with an automatically sized 20,626 MiB expert cache. [Timings and comparison with Maya](docs/ds41-llama-fit-dec24.md).
- **DeepSeek engine updates.** NInfer-all 2026-12-24.5 reached 172.0 tok/s at eight streams (+9.8%). Maya v1.2.39 produced 148.3 tok/s short code and finished the ~83.6K request in 32.0 s. llamAmpere v0.9.3 reached 22.6 tok/s short code and 62.4 tok/s at eight streams. [Comparison and probe logs](docs/ds41-llama-fit-dec24.md).

## 2026-12-23

- **DeepSeek-V4.1-Flash-1214 overnight on 3× RTX 3090.** NInfer-all completed the extended suite (120.4 tok/s short code, 156.7 tok/s at eight streams, 162/164 HumanEval `low`). llamAmpere reached 22.7 tok/s short code and completed screening. llama.cpp failed to start due to a CUDA allocation error. [Comparison and timing notes](docs/ds41-overnight-dec22.md).

## 2026-12-22

- **ReBAR 3× 32 GiB, ACS fix & `52.1 GB/s` BAR1 P2P (`docs/ds41-maya1235-rebar-p2p-dec22.md`, `results/ds41-dec22/`):**
  - Enabled permanent **32 GiB BAR1** on GPU 1 (`0000:82:00.0`) via `geforce-bar1-resize` (`0fe3e4b2`, `--layout off --driver-option off`), fixed ACS root-port typo `0000:c0:01.1` → `0000:c0:03.1`, and set `memlock unlimited`.
  - `p2pBandwidthLatencyTest`: **`26.30–26.40 GB/s`** uni (vs `11.26–11.77`), **`51.96–52.14 GB/s`** bi (vs `14.92–16.55`), **`1.03–1.06 us`** GPU-GPU latency (vs `11.44–16.02`), `owner_verify --peer` **6/6 PASS**, clean `dmesg`.
- **DeepSeek-V4.1-Flash-1214 on `Project Maya v1.2.35` (`3× RTX 3090 TP3`):** Baseline `p8` **`148.6`** `short_code off`, **`3,314 / 80.8`** @102K, **`142.9` @8** (`182.2` @8 DSpark OFF), **161/164 (98.2 %)** HE `off` / **159/164 (97.0 %)** HE `low`, `9/9` agent (`p4` `79.0 tok/s`). Hypotheses `H1–H6` + `DS4_AR_P2P=1`: `p8` `reserve=600` **`154.5` @8 (+8.1 %)** & `club` T=0 **`93.7 / 132.8`**; `p1` `reserve=1700` full-VRAM P2P (`1,347.5 MB` GPU 0) **`174.8` peak** & **`2,972 / 84.5`** @83.6K.
- **Qwen4-35B-A3B on `seppia v0.8.2` (`ddf065c`, CUDA 13.4, GPU 0):** Upgraded from `v0.6.4` (`cu132`) to **`Tree-DFlash2 int8 + Suffix`** (`l2_hints=ON`, `moe_mma=ON`, `mega_graph=ON`, PR #507, 40/40 VRAM): **`514.8 / 469.8`** code (**+17.3 %** vs `438.8`), **`242.0 / 246.1`** @40K think (`22.02 GiB`, `320 W` runtime PL).

## 2026-12-21

- **Extended 1× RTX 3090 models & engine upgrades (`docs/new-models-dec21.md`, `results/new-models-dec21/`):**
  - **`Gemma 4 26B-A4B-it`** (`UD-Q4_K_XL` + external `MTP n_max=8`, `128K q8_0`, `19.9 GiB`): new 1× RTX 3090 record — **162/164 (98.8 %) HE `off` in `82.8 s`** (**582.9 agg wall**, `6.25×` faster than Inkling 2 Mini `b13559`), **284.9 EN / 298.0 RU** honest decode, **282.5 / 643.1 / 791.2** batch, `255.6` btree (`True`), `9/9` agent (`68.7s`), `0/10` refusals, `4/7` panel.
  - **`Strata feat/looped-qwen4exp` + `DFlash2` (`Qwen3.8-Flash-Next` 88 GB, `128K int8`, `--ple-io ram`)**: **168.2 EN / 178.6 RU** (`2.20× / 2.30×` vs `b13559`), **172.7** btree (`3.47×`), **3,652 / 109.1** @104K (**10.4× prefill / 2.38× decode**), **9/9** agent (`65.1s`, `4.78×`), **157/164** HE `off` (**`269.7s`, `5.31×`**). Documented `drafting.apply()` stripping pitfall (`negative-results.md` #28).
  - **`Project Maya maya-ik2` + pinned `dspark` (`Inkling 2 Mini`, `128K FP8`)**: **302.0 EN / 210.7 RU** (`2.07× / 1.80×` vs `b13559`), **452.7** btree (`2.11×`), **2,140 / 115.8** @107.7K, `8/9` agent (`81.8s`), `147/164` HE `none` (`rlen=0`, `145.9s`), `159/164` HE `low` (`557.0s`). Documented `b13559` GGUF `none` template bug (#26) and `unsloth` 481M `dspark` missing `dspark_hidden_out` (#27).
  - **`NemoChonk-Nano-95B-A7B-Preview` (`chonk.cpp v1.2.2 --ubatch 512`)**: **99.4 EN / 107.6 RU** (`16K`, `+1,166 MiB` expert cache), `97.5 / 104.6` (`32K`), `125.5 / 134.9` batch 4/8 (`-np 4`, `+30–40%`); noted prefill drop `1,607 → 455 tok/s` (#29).
  - **`Inkling 2 Mini` (`b13559`)**: **162/164 (98.8 %) HE `low`** (`517.9s`), `117.0 RU / 146.0 EN`, `9/9` agent (`15.5s`), `6/7` panel, `0/10` refusals.
  - **`Qwen3.8-27B`** (`UD-Q5_K_M` + embedded `draft-mtp`, `64K q8_0`): **160/164 (97.6 %) HE `off`** (`289.0` wall), `103.0` honest decode (`91.1 %` MTP accept), `82.7 / 227.5 / 299.3` batch, `5/7` panel, `0/10` refusals.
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
