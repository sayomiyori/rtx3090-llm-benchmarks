<div align="center">

<img src="assets/hero-banner.svg" alt="rtx3090-llm-benchmarks — Qwen4, Glimmer 1.5, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1214 on 1x-3x RTX 3090" width="100%" />

<p>
  <img src="https://img.shields.io/badge/LANG-English-DC2626?style=flat-square&labelColor=140F11" alt="English" />
  <a href="README.ru.md"><img src="https://img.shields.io/badge/LANG-%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-3A262B?style=flat-square&labelColor=140F11" alt="Русский" /></a>
  <a href="https://github.com/sayomiyori/rtx3090-llm-benchmarks/actions/workflows/verify.yml"><img src="https://img.shields.io/github/actions/workflow/status/sayomiyori/rtx3090-llm-benchmarks/verify.yml?branch=main&style=flat-square&label=CI&labelColor=140F11" alt="CI Status" /></a>
  <a href="https://sayomiyori.github.io/rtx3090-llm-benchmarks/"><img src="https://img.shields.io/badge/LIVE-Interactive%20Dashboard-DC2626?style=flat-square&logo=githubpages&logoColor=F4EEEC&labelColor=140F11" alt="Interactive Dashboard" /></a>
  <a href="https://github.com/sayomiyori/rtx3090-llm-benchmarks/stargazers"><img src="https://img.shields.io/github/stars/sayomiyori/rtx3090-llm-benchmarks?style=flat-square&logo=github&logoColor=F4EEEC&color=F59E0B&labelColor=140F11" alt="GitHub Stars" /></a>
  <a href="llms.txt"><img src="https://img.shields.io/badge/AI-llms.txt-3A262B?style=flat-square&labelColor=140F11" alt="llms.txt" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-3A262B?style=flat-square&labelColor=140F11" alt="MIT License" /></a>
</p>

<p>
  <a href="#which-model--engine-should-i-run"><img src="https://img.shields.io/badge/01-Decision%20Matrix-DC2626?style=flat-square&labelColor=140F11" alt="Decision Matrix" /></a>
  <a href="#pareto-frontier"><img src="https://img.shields.io/badge/02-Pareto%20Frontier-8F292F?style=flat-square&labelColor=140F11" alt="Pareto Frontier" /></a>
  <a href="#grand-benchmark-matrix"><img src="https://img.shields.io/badge/03-All%205%20Models-8F292F?style=flat-square&labelColor=140F11" alt="All 5 Models" /></a>
  <a href="#what-actually-moved-the-needle"><img src="https://img.shields.io/badge/04-Optimization%20Playbook-3A262B?style=flat-square&labelColor=140F11" alt="Optimization Playbook" /></a>
  <a href="#negative-results--traps"><img src="https://img.shields.io/badge/05-Negative%20Results-3A262B?style=flat-square&labelColor=140F11" alt="Negative Results" /></a>
  <a href="#quickstart-recipes"><img src="https://img.shields.io/badge/06-Recipes-8F292F?style=flat-square&labelColor=140F11" alt="Recipes" /></a>
</p>

<p>
  <a href="assets/dashboard/badge-solo-speed.svg"><img src="assets/dashboard/badge-solo-speed.svg" alt="915.9 tok/s peak solo decode on Qwen4 TP3 P2P (693.5 1x PR #713)" width="32%" /></a>
  <a href="assets/dashboard/badge-fleet-batch.svg"><img src="assets/dashboard/badge-fleet-batch.svg" alt="4,729 tok/s aggregate across 48 concurrent streams (QEngine 2.4 stock)" width="32%" /></a>
  <a href="assets/dashboard/badge-humaneval.svg"><img src="assets/dashboard/badge-humaneval.svg" alt="98.8% HumanEval pass@1 (162/164) on DeepSeek-V4.1-Flash-1214" width="32%" /></a>
</p>

<p>
  <a href="assets/dashboard/badge-giant-moe.svg"><img src="assets/dashboard/badge-giant-moe.svg" alt="748B DeepSeek-V4.1-Flash-1214 running at 97-118 tok/s on 2x RTX 3090" width="32%" /></a>
  <a href="assets/dashboard/badge-context-1m.svg"><img src="assets/dashboard/badge-context-1m.svg" alt="1M verified context on Qwen4 seal2 KV (10,407 tok/s prefill @104K)" width="32%" /></a>
  <a href="assets/dashboard/badge-speculative.svg"><img src="assets/dashboard/badge-speculative.svg" alt="7.3x draft-tree speedup on Glimmer 1.5 glimmer-turbo (55.5 to 404.9 tok/s)" width="32%" /></a>
</p>

</div>

---

**The reference RTX 3090 local LLM benchmark hub before you tune a single flag.** Five frontier open-weight models — **Qwen4-35B-A3B**, **Muse Glimmer 1.5 30B**, **GLM-5.3-Flash (321B-A18B)**, **DeepSeek-V4.1-Flash-1214 (748B)**, and **Hy4.1-Flash (220B-A12B + 63.5B Engram)** — measured head-to-head on **1×, 2×, and 3× NVIDIA RTX 3090 (24 GiB, `sm_86`, 3×32 GiB BAR1 P2P at 52.1 GB/s bi / 26.4 GB/s uni, no NVLink)** + **AMD EPYC 7543** + **503 GiB RAM** across 12+ inference engines (`seppia d1d7b4f–v0.8.8/PR #713`, `QEngine 2.2.0–2.5.0`, `qwen4_fast v0.4.1`, `Project Maya v1.2.32–1.2.40`, `Basalt-Ampere v0.11.0-ampere.2`, `NInfer-all`, `glimmer-turbo`, `chonk.cpp v1.2.2`, `llama.cpp b13413–b13683`, `llamAmpere v0.9.0.5–v0.9.3`, `Strata`, `RustingStrata v1.8.9`, `vLLM 0.34.0`).

- **Interactive web dashboard & filterable tables:** [sayomiyori.github.io/rtx3090-llm-benchmarks](https://sayomiyori.github.io/rtx3090-llm-benchmarks/)
- **Machine-readable dataset:** [`benchmarks/results.json`](benchmarks/results.json) · **AI agent index:** [`llms.txt`](llms.txt)
- **Honest rules:** Every number carries exact GPU count, engine, weights, drafter, reasoning effort, context depth, and counting method. Stock clocks and reversible `+1000 MHz` GDDR6X OC are strictly separated. Negative results, crashes, and discarded contaminated runs are published openly.
- **Latest Hy4.1-Flash (`2026-12-25 / 2026-12-26`, 6 engines on 3× RTX 3090):** **`Basalt-Ampere v0.11.0-ampere.2` (`INT4-Q4_K`, `--ple-io ram`)** reached `65.3` solo (`66.9` sweep), **`173.8` FULL / `180.3` sweep `@8`**, `1,924 / 61.0` @81.8K, `67.2` B-tree (`True`), **`9/9` agent serial (`431.4 s`) & `p4` (`269.0 s`, `89.8 tok/s`)**, and **`154/164 (93.9 %)` HE `off` (`237.4 s`)**. **`Maya v1.2.40 Maya-S` (`IQ2_S` + `DFly2.1`, 100% VRAM)** hit **`112.5 tok/s` solo** and **`96.3` @81.8K** (`153/164` HE in `176.0 s`, `6/9` agent). Curated logs: [`results/hy41-dec26/`](results/hy41-dec26/) · Full 6-engine sweep: [`3x3090-moe-flash-lab`](https://github.com/sayomiyori/3x3090-moe-flash-lab).
- **Latest Qwen4 (`2026-12-25 / 2026-12-30`, `seppia v0.8.5`–`v0.8.7`, `main v0.8.8` & `PR #713`):** On 1× RTX 3090, `seppia v0.8.5` reached **`1,330.4 tok/s @8`** (`int8` 262K) and **`155/164 (94.5 %)` HumanEval `off` in `41.1 s`**, `v0.8.6-pre` fixed `#605` (`7,665` @104K) and hit `1,255.2 @4` (`seal2`), and on Dec 30 **`PR #713`** (`2329333d`, `sm_86` pack on `320 W` GPU 0) set new 1-card records at **`693.5 tok/s`** (`seal2 512K`), **`689.3 tok/s`** (`seal2 1M`), **`298.9` `T=0.6` / `325.8` `T=0`** prose, `1,270.7 @4` (`int8`), and **`509.8 tok/s`** on 4-stream XGrammar JSON-schema with `--max-batch 4` (+57.7 % vs `v0.8.2`). Official `v0.8.7` (`155/164` HE, `6,434` @214K `1M`) regressed `>2K` decode (`btree 361`) and auto-capped `seal2` to `slots=2`, both fixed by `#713` / `--max-batch 4`. Full 36-stage log: [`qwen4-35b-a3b-lab`](https://github.com/sayomiyori/qwen4-35b-a3b-lab).
- **Latest DS4.1 on 3× RTX 3090 TP3 (`2026-12-22 / 2026-12-24`):** Permanent **3× 32 GiB BAR1** + ACS `0000:c0:03.1` fix delivered **`51.96–52.14 GB/s` bi / `1.03–1.06 us`** P2P. **DeepSeek-V4.1-Flash-1214** on `Maya v1.2.35–1.2.39` TP3 reached **`157.9` solo (`175.6` peak)**, **`154.5 @8` DSpark / `182.2 @8` DSpark OFF**, **`3,452 / 81.6` @102K**, **`161/164` HE `off` in `291.9 s`**, and **`32.0 s` @83.6K**; **`NInfer-all 2026-12-24.5`** hit **`172.0 @8`** and **`162/164` HE `low`**; corrected **`llama.cpp b13683`** reached `58.1 tok/s`. Details: [`docs/ds41-maya1235-rebar-p2p-dec22.md`](docs/ds41-maya1235-rebar-p2p-dec22.md), [`docs/ds41-overnight-dec22.md`](docs/ds41-overnight-dec22.md), [`docs/ds41-llama-fit-dec24.md`](docs/ds41-llama-fit-dec24.md).

---

## Which Model & Engine Should I Run?

| Goal | Hardware | Winner | Key Verified Numbers | Exact Setup |
| :--- | :---: | :--- | :--- | :--- |
| **Fastest solo coding & agents** | 1× 3090 | **Qwen4-35B-A3B** | **693.5 tok/s** (`seppia PR #713` `320W`) · **691.2** (`d1d7b4f`) · **1,330.4 @8** &amp; **800.4 HE wall (41.1 s)** (`v0.8.5`) · **10,407 prefill** (`v0.8.2`) | `seppia` (`v0.8.2`–`PR #713`) / `qwen4_fast v0.4.1` / `QEngine 2.5.0` |
| **Highest HumanEval accuracy** | 2× / 3× 3090 | **DeepSeek-V4.1-Flash-1214** | **162/164 (98.8 %)** (`Maya 2× off` 424 s &amp; `NInfer 3× low`), **157.9 solo / 182.2 @8** (`Maya TP3`) | `maya-ds4` `tp3` (`DS4_AR_P2P=1`) or `tp2u`, `NInfer-all` |
| **Best 1× 3090 quality + format** | 1× 3090 | **Muse Glimmer 1.5 30B** | **161/164 (98.2 %)** HE `low`, **7/7** `panel`, **404.9 tok/s** (`426.9` warm, **92.1** @91K) | **`glimmer-turbo`** `IQ4_XS` + `dflash-BF16` tree (`207 @1 / 375.4 @8`) |
| **1M context on one card** | 1× 3090 | **Qwen4-35B-A3B** | **974K–1,021K**, **136–166 tok/s**, 2/2 needles, **9,622 prefill** (`v0.8.2`) | `seppia` + **`seal2` KV** (`int8` crashes at 1M) |
| **Giant 321B MoE on 2 cards** | 2× 3090 | **GLM-5.3-Flash `Maya-S24`** | **69.3 tok/s** (+41 % vs `Maya-M` 2×), **153/164** HE, 2,088 prefill | `maya` v1.2.32 MTP `--prefill 32768` |
| **Giant 748B MoE high batch** | 2× / 3× 3090 | **DeepSeek-V4.1-Flash-1214** | **182.2 @8** (`Maya TP3` DSpark OFF) · **172.0 @8** (`NInfer TP3`) · **117.8 @8** (2× `tp1`) | `maya-ds4` TP3 (`DS4_TP_UNEVEN_HEADS=1`) / `NInfer-all` |
| **Giant 220B MoE INT4 agents & batch** | 3× 3090 | **Hy4.1-Flash (`Basalt-Ampere` / `Maya-S`)** | **173.8–180.3 @8**, **9/9** agent (`p4 89.8`), **154/164** HE (`Basalt`) · **112.5 solo / 96.3 @82K** (`Maya-S`) | `Basalt-Ampere v0.11.0-ampere.2` (`INT4-Q4_K`) / `Maya-S` (`IQ2_S`) |
| **Max solo TP3 & multi-agent fleet** | 3× 3090 | **Qwen4-35B-A3B** | **915.9** TP3 P2P (`953.2` peak) · **4,729.0 tok/s @48 stock** | `QEngine 2.4.0` `--replicas 0` (TP3) or `--replicas 3` (`B`) |

---

## Pareto Frontier

<p align="center">
  <img src="assets/dashboard/chart-4model-frontier.svg" alt="Pareto Frontier: HumanEval pass@1 vs Honest Decode Speed across Qwen4, Glimmer 1.5, GLM-5.3-Flash, and DeepSeek-V4.1-Flash-1214" width="100%" />
</p>

Top-right is **both faster and smarter** under an identical fair `--max-tokens 16384` HumanEval budget:
- **DeepSeek-V4.1-Flash-1214 (`off`)** owns peak accuracy (**98.8 %, 162/164**) at **97.0 tok/s** on just two cards.
- **Muse Glimmer 1.5 30B (`low`)** hits **98.2 % (161/164)** on **one** card at **144–363 tok/s** with perfect **7/7** strict formatting.
- **Qwen4-35B-A3B (`xhigh`)** dominates speed-at-quality: **97.6 % (160/164)** at **498 tok/s wall** — **5× faster** than DS4 and **3.5× faster** than Glimmer.

---

## Grand Benchmark Matrix

| Metric (`low`, 128K ctx unless noted) | Qwen4-35B-A3B (1× `seppia` + DF2) | Glimmer 1.5 30B (1× `llama.cpp` + df2) | GLM-5.3-Flash (`Maya-M` 3× / `S24` 2×) | DeepSeek-V4.1-Flash-1214 (2× `tp2u` / 3× `tp3`) | Hy4.1-Flash (`Basalt` INT4 / `Maya-S` IQ2_S 3×) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Architecture | ~3B / 35B MoE | 30B dense | ~18B / 321B MoE | 748B MoE (`Maya-XS`) | 12B / 220B MoE (+63.5B Engram) |
| `short_code` (honest wall) | **575.8** (`667.1` `off`) | 363.1 (`404.9` turbo) | 64.6 (`M`) / 67.0 (`S24` 2×) | 97.0 (`2× off`) / **157.9** (`3× TP3 off`) | 65.3 (`Basalt off`) / **112.5** (`Maya-S off`) |
| `batch` 1 / 4 / 8 (agg tok/s) | **469.2 / 487.2 / 487.8** | 157.3 / 286.8 / 323.2 | 56.8 / 89.5 / 95.5 (`M` 3×) | 102.0 / 143.3 / 154.5 (`TP3`) · **182.2 @8** (`DSpark off`) | 63.6 / 127.4 / **173.8** (`180.3` sweep, `Basalt`) |
| `realdepth` prefill / decode (~82–104K) | **6,851 / 411.7** | 1,267 / 70.3 | 2,378 / 64.5 (`M` 3×) | **3,452 / 81.6** (`3× TP3`; `2×`: 1,649 / 63.5) | 1,924 / 61.0 (`Basalt`) · 1,457 / **96.3** (`Maya-S`, @81.8K) |
| `club` T=0.6 narr / code | **252.0 / 405.2** | 71.1 / 132.3 | 63.3 / 74.8 (`M` DF2) | 88.9 / 121.9 (`TP3`; `2×`: 69.0 / 87.9) | 62.2 / 63.8 (`Basalt`) · **110.8 / 110.5** (`Maya-S`) |
| `club` T=0 narr / code | **314.2 / 474.1** | 67.2 / 126.0 | 63.9 / 75.5 (`M` DF2) | 93.7 / **132.8** (`TP3`; `2×`: 69.1 / 92.3) | 62.5 / 64.1 (`Basalt`) · **110.5 / 110.5** (`Maya-S`) |
| `long_gen` (1,500 tok RU prose) | **236.9** | 57.7 | 60.3 (`M` MTP) | 81.3 (`TP3`) / 58.2 (`2×`) | — |
| `panel` (7 strict format checks) | 5/7 | **7/7** | 3/7 (`<\|user\|>` leak) | **7/7** (`TP3`) / 6/7 (`2×`) | 6/7 (`Basalt`/`Maya-S`) · **7/7** (`Maya-M`) |
| `agent_loop` serial (9 tasks) | **9/9, 3.4 s/task** | 9/9, 7.8 s/task | 9/9, 15.5 s/task (`M` DF2) | 9/9, 23.4 s (`TP3`) / 47.7 s (`2×`) | **9/9, 47.9 s/task** (`Basalt`) · 6/9 (`Maya-S`) |
| `agent_loop` p4 (pass, wall tok/s) | **9/9, 331.2** | 9/9, 126.8 | 9/9, 38.2 (`M` DF2) | 9/9, 79.0 (`TP3`) / 58.0 (`2×`) | **9/9, 89.8** (`Basalt`, `269.0 s`) |
| `needle` (~100–120K) | 2/2 | 2/2 | 2/2 (`M` 3×) | **2/2 @120,425** (1,559 prefill) | — |
| `refusal` (10 prompts, `MAX=8192`, stock) | **0/10** (all) | 1/10 (`low`), 0/10 (`high`) | **0/10** (`low`/`high`) | **0/10** (`low`/`high`) | **0/8** (`Basalt`, timeout #9) · 3/10 empty (`Maya-S`) |
| HumanEval `low` / `off` (`max=16384`) | 154 (`low`) / 153 (`off`) | **161/164 (98.2 %)** | 157/164 (95.7 %) / 153 (`S24`) | 156–159 (`low`) / **161–162 (`off`)** | **154/164 (93.9 %, `Basalt off`)** / 153 (`Maya-S off`) |
| HumanEval **best effort** | 160/164 (`xhigh`, 97.6 %) | 161/164 (`low`, 98.2 %) | 158/164 (`high`, 96.3 %) | **162/164 (`2× off` & `NInfer 3× low`, 98.8 %)** | 154/164 (`Basalt off`, 93.9 %) |
| Deepest verified context | **1M** (`974K–1,021K`) | 128K (`q8_0`, `-kvu`) | 128K (`kv-streaming`) | 128K (`needle` @120.4K) | 128K (`realdepth` @81.8K) |

---

## Throughput & Concurrency

<p align="center">
  <img src="assets/dashboard/chart-4model-throughput.svg" alt="Throughput Comparison Across 4 Models (honest wall tok/s)" width="100%" />
</p>

## Reasoning Effort Scaling

<p align="center">
  <img src="assets/dashboard/chart-effort-scaling.svg" alt="Reasoning Effort Scaling: HumanEval pass@1 vs Total Tokens Burned" width="100%" />
</p>

Three **opposite** behaviors under the exact same 16,384-token budget:
- **DeepSeek-V4.1-Flash-1214 (`off` > `low`):** Disabling thinking hits **162/164 (98.8 %)** in **27.1K tokens** (424 s). Enabling `low` burns **220.1K tokens** (8.1× more) and drops 6 tasks (**95.1 %**).
- **Muse Glimmer 1.5 30B (saturated at `low`):** `low` hits **161/164 (98.2 %)** in **44.0K tokens**; `xhigh` burns **365.6K tokens (8.3×)** and drops to **159/164**.
- **Qwen4-35B-A3B (scales with effort):** `153 → 154 → 157 → 160/164 (97.6 %)` from `off` to `xhigh` while staying near **500 tok/s wall**.

## What Actually Moved the Needle

<p align="center">
  <img src="assets/dashboard/chart-optimization-deltas.svg" alt="Before and After Measured RTX 3090 Optimizations" width="100%" />
</p>

| Optimization | Exact Flag / Env Var | Before | After | Gain |
| :--- | :--- | ---: | ---: | ---: |
| Glimmer DFlash2 + `b13559` | `--spec-type draft-dflash2 --spec-draft-n-max 16 -kvu` | 55.5 | **381.5 tok/s** (`372.0 @8`) | **6.9×** |
| Qwen4 BAR1 P2P + QEngine 2.4 TP3 | `gpu-unlock` + `nvidia-open-p2p` + `QEngine --replicas 0` | 508.6 (`1× QE 2.2`) | **915.9 tok/s** (`953.2` peak) | **+80 %** |
| Qwen4 3-card fleet (stock 0 MHz) | `QEngine 2.4.0 --replicas 3` (`B` INT4, @48 streams) | 4,037.5 (`2.2.0` stock) | **4,729.0 tok/s** | **+17 %** |
| Qwen4 cold prefill @104K (`seppia`) | `seppia v0.8.2` (`int8` 262K / `seal2` 512K) | 7,688 / 6,851 | **10,407 / 9,622 tok/s** | **+35–36 %** |
| GLM-5.3 PCIe split tuning | `MAYA_GLM_PCIE_SHARE=0.25` (30 CPU threads) | 40.6 (`0.75`) | **62.2 tok/s** | **+53 %** |
| GLM-5.3 smaller pack (2×3090) | `Maya-S24` vs `Maya-M` (MTP `--prefill 32768`) | 49.2 | **69.3 tok/s** | **+41 %** |
| DS4.1 uneven TP2 GGUF split | `MAYA_DS4_TP_GGUF_UNEVEN=1 --tp 2` (2×3090 @8) | 90.5 | **109.0 tok/s** | **+20 %** |
| DS4.1 disable DSpark at high batch | `--dspark none` (`tp1` 2×3090 @8 streams) | 90.5 | **117.8 tok/s** | **+30 %** |
| DS4.1 disable thinking for coding | `enable_thinking: false` on HumanEval | 2,387.6 s (95.1 %) | **423.8 s (98.8 %)** | **5.6× faster** |

## Dec 20–21 Engine Refresh: Before → After

All refresh runs ran on **GPU 1 (stock 0 MHz)** except `QEngine v2.5.0 TP2` on GPUs `[1,2]`. Raw sanitized logs live in [`results/engine-refresh-dec20/`](results/engine-refresh-dec20/).

| Engine | Before → After | Model | Key Measured Change | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **`seppia`** | `d1d7b4f` / `v0.7.0` → **`v0.8.2`** (`cu134`) | Qwen4 `UD-IQ4_XS` + DF2 | Solo `int8` `691.2 → 475.1` (`474.5` `--max-batch 1`); **`104K` cold prefill `7,688 → 10,407` (+35 %)** / `seal2` **`9,622` (+36 %)**; **`seal2 512K batch @8`: `791.9 tok/s` (0 err, fixes `@4` crash!)**; `agent_serial` `9/9, 5.4 s`; `HE low` `151/164` | Huge prefill & batch fix; solo decode regressed |
| **`QEngine`** | `2.2.0` / `2.4.0` → **`2.5.0`** (`2cfbac7`) | Qwen4 `B` & `A-KF` | `1× B`: `522.7 → 674.3 →` **`680.7` (`697.1` warm)**, `1,198.2 @8`, `1,655.5 @32`, `104K` cold **`8,337 / 259.6`**; `1× A-KF`: `571.1 → 576.9` (`586.6` warm), `104K` cold **`9,315 / 270.6`** (*171K `17,055–17,199` hit prefix cache*). Stage 32 `2.4.0` holds **`915.9` TP3 B** & **`4,729.0 @48` stock** | **New 1× QEngine best**; `TP2 [1,2]` hit P2P data-check fail → host-staged (`676.9` / `2,065.5 @32`) |
| **`llamAmpere`** | `v0.9.0.5` → **`v0.9.1.2`** (`cuda12`) | Qwen4 & Glimmer 1.5 | Qwen4: `369.0 → 375.5` (`384.4` warm), B-tree `351.5 → 360.8`, `104K` `3,319 / 208.2`. Glimmer: `311.1` solo, **`367.0 @8` (+13.6 % vs `b13413`)**, **`91K` prefill `1,343` (+6 %)** | Modest Qwen4 lift; strong Glimmer batch & prefill |
| **`llama.cpp`** | `b13413` (`cu132`) → **`b13559`** (`cu135`) | Glimmer 1.5 `IQ4_XS` + df2 | **`short_code`: `363.1 → 381.5 tok/s`** (**6.9×** over 55.5), B-tree `266.1` (`True`), **`batch 1/4/8`: `159.9 / 338.5 / 372.0` (+15.1 % @8)**, `91K` `1,268 / 66.3` | Strong upstream jump (surpassed by `glimmer-turbo`) |

## New Dec 2026 Engines Tested (`last30days` Discovery)

Raw sanitized logs live in [`results/new-engines-dec21/`](results/new-engines-dec21/). Both engines ran cleanly on **1× RTX 3090 (GPU 1, stock 0 MHz)** using our existing `UD-IQ4_XS` weights (zero duplicate model downloads; only `dflash2_q4.q4iq` 402 MB and `dflash-BF16.gguf` 5.2 GB drafters were fetched).

| New Engine | Model | `short_code` | `btree` | `club` T=.6 / T=0 | `batch 1/4/8` | `realdepth` (~91–104K) | `agent_serial` / HE | Verdict |
| :--- | :--- | ---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **[`qwen4_fast v0.4.1`](https://github.com/chenwainuo/qwen4_fast)** | Qwen4 `UD-IQ4_XS` (`.q4iq`, `262K int8`, `hybrid`) | `633.5 off` / `455.6 low` | `466.8` (`True`, 10 cls) | **`308.3/505.2`** · **`299.5/510.7`** | **`564.9`** / `563.8` / `564.2` (1-slot) | `5,096 / 280.8` | `9/9, 6.0s` · **`155/164 off` (`666.5` wall!)** | **New 1× Qwen4 HE `off` & `club` champion** (+15.5 % HE wall, +19–25 % `club`) |
| **[`glimmer-turbo`](https://github.com/NevermindNilas/glimmer-turbo)** | Glimmer 1.5 `IQ4_XS` + `dflash-BF16` (`tree` `-np 1` / `df2` `-np 8`) | **`404.9`** (`426.9` warm) / `396.5` | **`301.9`** (`True`, 10 cls) | **`90.8/171.2`** · **`97.7/154.1`** | **`207.0 / 365.7 / 375.4`** | `1,233` / **`92.1`** (+39 %!) | **`9/9, 6.8s`** (-13 %) | **New Glimmer 1.5 champion on EVERY 1× metric** (**7.3×** over 55.5) |

Other Dec 2026 engines reviewed via `/last30days` (not benchmarked on this rig yet):
- [`Indras-Mirror/Xolotl`](https://github.com/Indras-Mirror/Xolotl) (634★) — Strata fork with custom XQ-EXL3 weights for DS4.1-1214 (126 GiB) & Qwen4 (29 GB).
- [`satellitedown/qwengine`](https://github.com/satellitedown/qwengine) (275★, v2.2) — C++20/CUDA NVFP4 engine for Qwen4-35B-A3B (requires NVFP4 checkpoint; claims 506 tok/s on 3090).
- [`jesdga95/basalt`](https://github.com/jesdga95/basalt) (8.9K★, v0.10.0) — Blackwell-only (`sm_120`/`sm_121`); community Ampere fork exists separately.
- [`V3sr/chonk.cpp`](https://github.com/V3sr/chonk.cpp) (293★, v1.2.2) — **benchmarked below** on `NemoChonk-Nano-95B-A7B` (**1.77×** vs `b13559`, **7/7** panel).
- [`ashalliants/ninfer-3090`](https://github.com/ashalliants/ninfer-3090) (145★) — targets Qwen3.8-27B (`.ninfer` format).
- [`StuartRiffle/Flashbang`](https://github.com/StuartRiffle/Flashbang) (v0.17.0) — Windows-only installer currently (`Flashbang-Setup-0.17.0.exe`).
- [`freriadoc/Avalon`](https://github.com/freriadoc/Avalon) (661★) & [`lxe/dsx`](https://github.com/lxe/dsx) (126★) — RAM-tiering / T16 engines superseded on our 24 GB VRAM-resident / Maya `maya-ds4` setups.

## Extended 1× RTX 3090 Models (Dec 21, `last30days` Picks & Engine Upgrades)

Full tables, sweeps, before/after engine upgrades, and winning launch commands: [`docs/new-models-dec21.md`](docs/new-models-dec21.md) · Raw logs: [`results/new-models-dec21/`](results/new-models-dec21/).

| Model | Best Engine & Setup (1× RTX 3090 stock) | `short_code` (honest) | `batch 1/4/8` | `realdepth` | `panel` / `refusal` | `agent_serial` | HumanEval (`max=16384`) |
| :--- | :--- | ---: | :--- | :--- | :--- | :--- | :--- |
| **Gemma 4 26B-A4B-it** (26B MoE) | `b13559` `UD-Q4_K_XL` + `MTP n_max=8`, `128K q8_0` | **284.9 EN / 298.0 RU** | **282.5 / 643.1 / 791.2** | 2,628 / 52.4 (`@108K`) | 4/7 · **0/10** | **9/9, 7.6s** (0.44 rep) | **162/164 (98.8 %)** `off`, **582.9 wall (`82.8s`!)** |
| **Inkling 2 Mini** (26.4B loop MoE) | **`maya-ik2`** + pinned `dspark` (`302 tok/s`) / `b13559` (`q8_0` HE) | **302.0 EN / 210.7 RU** (`maya`) | 111.4 / 178.6 / 179.9 (`p4`) | **2,140 / 115.8** (`@108K`) | 6/7 · **0/10** | 8/9, **9.1s** (`maya`) · **9/9, 15.5s** (`b13559`) | **162/164 (98.8 %)** `low` (`517.9s`, `b13559`) · `159/164` (`maya`) |
| **Qwen3.8-27B** (dense 27B) | `b13559` `UD-Q5_K_M` + embedded `draft-mtp`, `64K q8_0` | 103.0 (91.1 % MTP) | 82.7 / 227.5 / 299.3 | 1,109 / 72.7 (`@52K`) | 5/7 · **0/10** | 9/9, 18.5s (0.22 rep) | **160/164 (97.6 %)** `off`, 289.0 wall (`358.2s`) |
| **NemoChonk-Nano-95B** (95.2B MoE) | **`chonk.cpp v1.2.2`** `Q8_0-MXFP4` + `MTP-2`, `-ub 512` `32K` | **99.4 EN / 107.6 RU** (`16K`) | 77.5 / **125.5 / 134.9** (`-np 4`) | 1,607/81.2 (`-ub 4096`) · 455/78.4 (`-ub 512`) | **7/7** · **0/10** | 9/9, 19.5s (0.22 rep) | 156/164 (95.1 %) `low`, 93.2 wall (`1,579s`) |
| **Qwen3.8-Flash-Next** (125B `qwen4exp`) | **`Strata qwen4exp`** + **`DFlash2` `c=0.80`**, `128K int8` | **168.2 EN / 178.6 RU** (**2.30×**) | 86.5 / 92.8 / 93.9 (`nodraft`) | **3,652 / 109.1** (**10.4×**) | 6/7 · **0/10** | **9/9, 7.2s** (**4.78×**) | **157/164 (95.7 %)** `off`, **`269.7s` (5.31×)** (`159/164` `b13559`) |

**Headline wins:** **`Gemma 4 26B-A4B-it`** (`MTP n_max=8`, `19.9 GiB`) sets a new 1× RTX 3090 record: **`162/164 (98.8 %)` HumanEval in `82.8 s`** (**`6.25×`** faster than Inkling 2 Mini `b13559`) and **`791.2 tok/s` `@8` batch**. **`maya-ik2`** + pinned 384M `dspark` pushes `Inkling 2 Mini` to **`302.0 tok/s` EN / `452.7` B-tree**, and **`Strata feat/looped-qwen4exp + DFlash2`** turns 88 GB `Qwen3.8-Flash-Next` into **`178.6 tok/s` RU / `3,652 tok/s` prefill @104K (`10.4×` over `llama.cpp b13559`)**.

## Long Context & 9-Task Tool-Calling Agents

<p align="center">
  <img src="assets/dashboard/chart-depth-and-agents.svg" alt="Long Context Cold Prefill and 9-Task Agent Loop Latency" width="100%" />
</p>

---

## Negative Results & Traps

Full engineering ledger: [`docs/negative-results.md`](docs/negative-results.md). Highlights so you don't waste hours:

1. **Silent CPU fallback (`llama-server` b13413):** Without CUDA 13 libs on `LD_LIBRARY_PATH`, it silently ran on CPU at 9.7 tok/s. Always guard startup VRAM > 4 GiB.
2. **Buffered `content` inflation on `maya-ds4`:** With `reasoning_effort=low|high`, `content` flushes after reasoning completes (`t_end - t_first_content ≈ 0`), printing bogus **312 tok/s** (`short_code`), **619K tok/s** (`panel`), and **79K tok/s** (`needle`). Use `batch[1]`, `club_probe`, `realdepth`, `agg_wall_tps`, or `enable_thinking=false` (**97.0 tok/s** honest).
3. **`-np 8` without `-kvu` (`llama.cpp`):** Splits 128K into 8×16K slots and rejects 80K prompts with HTTP 400.
4. **`int8` KV crashes at 1M (Qwen4):** Segfaults/aborts in `qsa_indexer.cu:1409`; use `seal2` KV for 1M (`974K–1,021K` OK).
5. **`ngram-mod` memorization:** Printed 363.7 tok/s (100 % acceptance) on repeated `short_code` prompts — discarded.
6. **`realdepth_probe.py` TTFT bug:** Previously ignored `reasoning_content` tokens, inflating no-drafter Glimmer to 185 tok/s. Fixed in [`bench/realdepth_probe.py`](bench/realdepth_probe.py) and re-measured.
7. **`DS4_YOCO_CONE=1`:** No prefill gain at 102K (`1,880` vs `1,886` tok/s).
8. **3×3090 `tp2` fails (`tp3` needs `DS4_TP_UNEVEN_HEADS=1`):** `3` GPUs cannot divide `tp=2`. `tp3` requires `DS4_TP_UNEVEN_HEADS=1` (`64` heads / `8` groups) and was verified Dec 22–24 at `157.9` solo / `154.5–182.2 @8` on `Maya v1.2.35–1.2.39`.
9. **Discarded Dec 20 GPU 0 conflict runs:** Two mid-session Dec 20 3×3090 DS4 runs collided with an unrelated agent process on GPU 0 and were excluded completely; Dec 20 DS4 probes ran cleanly on GPUs `[1,2]`, and Dec 22–24 3×3090 TP3 runs used all 3 GPUs cleanly with GPU 0 idle.
10. **`seppia v0.8.5` `#605` SealKV prefill regression (fixed in `v0.8.6-pre`):** `v0.8.5` slowed SealKV 104K prefill 9.4× (`102.6 s` / `1,017 tok/s`) across `seal2`/`seal3`/`seal4`/`seal42` while `int8` stayed fast (`10.6 s`). `v0.8.6-pre` (`62c734ba`) restored `13.6 s` (`7,665 tok/s`, 7.5× fix) and lifted `seal2 @4` to `1,255.2`; `--gpu-plan` pinning (`#639`) remains open.
11. **Third-party 1,039 tok/s claim:** Did not reproduce on its own `c1json` harness (`553.9` max copy-heavy, `205–217` tool/free).

---

## Quickstart Recipes

```bash
# 1) Qwen4-35B-A3B on 1x RTX 3090 (fastest solo & 1M ctx)
# See https://github.com/sayomiyori/qwen4-35b-a3b-lab for build & BAR1 P2P scripts
seppia serve --model Qwen4-35B-A3B-UD-IQ4_XS.gguf --drafter dflash2 --kv seal2 --ctx 524288

# 2) Muse Glimmer 1.5 30B on 1x RTX 3090 (98.2% HE low, 7/7 panel, 372.5 tok/s)
llama-server -m Muse-Glimmer-1.5-30B-UD-IQ4_XS.gguf -ngl 99 -fa on \
  -c 131072 -ctk q8_0 -ctv q8_0 -np 8 -kvu \
  --spec-type draft-dflash2 -md dflash-Muse-Glimmer-1.5-30B-Q8_0.gguf -ngld 99 --spec-draft-n-max 16

# 3) DeepSeek-V4.1-Flash-1214 (748B) on 2x RTX 3090 (TP2 uneven winner, 98.8% HE off)
MAYA_DS4_TP_GGUF_UNEVEN=1 python maya.py --config maya-g12-tp2u.json --port 8091 --host 127.0.0.1
# Use --dspark on for solo/coding, OR --dspark none for highest @8 concurrency (117.8 tok/s)

# 4) GLM-5.3-Flash (321B-A18B) on 3x3090 (Maya-M) or 2x3090 (Maya-S24)
MAYA_GLM_PCIE_SHARE=0.25 python maya.py --config maya-glm-m-p32k.json --port 8091 --host 127.0.0.1
```

## Deep-Dive Docs & Sibling Repos

- **Docs:** [`docs/methodology.md`](docs/methodology.md) · [`docs/engines.md`](docs/engines.md) · [`docs/negative-results.md`](docs/negative-results.md) · [`benchmarks/results.json`](benchmarks/results.json) · [`llms.txt`](llms.txt)
- **Raw Data:** [`results/glimmer15/`](results/glimmer15/) · [`results/moe-flash/`](results/moe-flash/) · [`results/engine-refresh-dec20/`](results/engine-refresh-dec20/) · [`results/new-engines-dec21/`](results/new-engines-dec21/) · [`results/ds41-dec22/`](results/ds41-dec22/) · [`results/hy41-dec26/`](results/hy41-dec26/)
- **Sibling Labs:**
  - [`qwen4-35b-a3b-lab`](https://github.com/sayomiyori/qwen4-35b-a3b-lab) — full 36-stage Qwen4 log (8 engines, `seppia v0.8.5`–`PR #713`), BAR1 P2P DKMS scripts, 1M `seal2`, `QEngine --replicas 3`
  - [`glimmer15-lab`](https://github.com/sayomiyori/glimmer15-lab) — full Muse Glimmer 1.5 sweep (`n_max=3..32`, `Q4_K_XL`, `Q8_0`, reasoning levels)
  - [`3x3090-moe-flash-lab`](https://github.com/sayomiyori/3x3090-moe-flash-lab) — GLM-5.3-Flash (`Maya-M` + `Maya-S24`), DeepSeek-V4.1-Flash-1214 (`Maya-XS` TP2/TP3 + `NInfer-all`), and **Hy4.1-Flash** (`Basalt-Ampere` + `Maya-S`/`Maya-M` + `llama.cpp`)
  - [`rtx3090-videogen-lab`](https://github.com/sayomiyori/rtx3090-videogen-lab) · [`3x3090-ai-lab`](https://github.com/sayomiyori/3x3090-ai-lab)

MIT License for scripts, harness, and charts; model weights and inference engines carry their own licenses.
