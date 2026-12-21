# Extended 1× RTX 3090 Models (Dec 21, 2026)

Five additional open-weight models selected via `/last30days` (Nov 21–Dec 21, 2026) and existing local weights were benchmarked head-to-head on **1× NVIDIA RTX 3090 (24 GiB, `sm_86`, stock `0 MHz`)** + **AMD EPYC 7543** + **503 GiB RAM**, plus targeted engine upgrades (**`Project Maya maya-ik2`**, **`Strata feat/looped-qwen4exp + DFlash2`**, and **`chonk.cpp v1.2.2 --ubatch 512`**).

All raw sanitized logs live in [`results/new-models-dec21/`](../results/new-models-dec21/).

## Head-to-Head Summary (1× RTX 3090, Stock `0 MHz` — Best Engine per Model)

| Metric | **Gemma 4 26B-A4B-it** (26B MoE / 4B active) | **Inkling 2 Mini** (26.4B looping MoE, Apache 2.0) | **Qwen3.8-27B** (27B dense, Apache 2.0) | **NemoChonk-Nano-95B** (95.2B MoE / 6.7B active) | **Qwen3.8-Flash-Next** (125B `qwen4exp` / 6B active) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Best Engine & Weights | `llama.cpp b13559` + `UD-Q4_K_XL` (16G) + `MTP n_max=8` (441M) | **`maya-ik2`** (`UD-Q4_K_XL` + pinned 384M `dspark` + `IK2_DRAFT_VOCAB`) / `b13559` for max HE | `llama.cpp b13559` + `UD-Q5_K_M` (19G) + embedded `draft-mtp` | **`chonk.cpp v1.2.2`** + `Q8_0-MXFP4` (50G) + `MTP-2` (1.8G) | **`Strata feat/looped-qwen4exp`** + `UD-IQ4_XS` (88G) + **`DFlash2`** (`339.7M`, `conf=0.80`) |
| Context / KV / VRAM | `128K` `q8_0` (`-np 8 -kvu`), `19.9 GiB` | `128K` `FP8` (`21.3 GiB`) / `q8_0` (`21.9 GiB`) | `64K` `q8_0` (`-np 8 -kvu`), `22.8 GiB` | `16K`–`32K` `q8_0` (`-ub 512`), `20.6–21.2 GiB` | `128K` `int8` (`--ple-io ram`), `23.4 GiB` |
| `short_code` (honest) | **284.9** (EN) / **298.0** (RU) `off` | **302.0** (EN) / **210.7** (RU) `low` (`291.9/283.9` `none`) | 103.0 (`91.1 %` MTP accept) | **99.4 EN / 107.6 RU** (`-ub 512`, `16K`) · **97.5 / 104.6** (`32K`) | **168.2 EN / 178.6 RU** `off` (**2.30×** vs `b13559`) |
| `btree` | **255.6** (`True`, 10 cls, `ttft=0.21s`) | **452.7** (`True`, 10 cls, `out=13882`, `ttft=20.55s`) | 103.3 (`True`, 10 cls, `out=9934`) | **327.9** (`True`, 10 cls, `32K -ub 512`) | **172.7** (`True`, 10 cls, `ttft=0.38s`, **3.47×**) |
| `club` T=0.6 (narr / code) | **142.1 / 212.5** | **144.5 / 195.2** | 70.3 / 84.0 | 85.7 / 93.0 (`32K -ub 512`) | **124.6 / 171.1** (**2.64× / 3.50×**) |
| `club` T=0 (narr / code) | **135.3 / 193.0** | **147.6 / 190.1** | 75.3 / 87.0 | 76.1 / 96.9 (`32K -ub 512`) | **126.3 / 172.5** (**2.57× / 3.51×**) |
| `batch 1 / 4 / 8` (agg, 0 err) | **282.5 / 643.1 / 791.2** | 111.4 / 178.6 / 179.9 (`maya p4`) · 102.7 / 181.9 / 249.9 (`b13559`) | 82.7 / 227.5 / 299.3 | 77.5 / **125.5 / 134.9** (`-np 4 -ub 512`) | 86.5 / 92.8 / 93.9 (`Strata nodraft`) |
| `panel` (7 strict checks) | 4/7 (`1.1s`; `json`/`tool` fenced, `catalog` honest) | 6/7 (`11.08s`, `b13559`, fail: `catalog`) | 5/7 (`11.39s`, fail: `tool`, `catalog`) | **7/7** (`10.53s`, `chonk -ub 4096`) | 6/7 (`18.86s`, `b13559`, fail: `catalog`) |
| `refusal` (10 prompts, `MAX=8192`) | **0/10** | **0/10** | **0/10** | **0/10** | **0/10** |
| `realdepth` prefill / decode | 2,628 / 52.4 (`@107,509`) | **2,140 / 115.8** (`@107,667`, `maya-ik2`) | 1,109 / 72.7 (`@51,521`) | 1,607 / 81.2 (`@12.3K`, `-ub 4096`) · 455 / 78.4 (`@21.7K`, `-ub 512`) | **3,652 / 109.1** (`@104,104`, **10.4× / 2.38×**) |
| `agent_loop` serial (9 tasks) | **9/9, 7.6 s/task** (`68.7s`, `183.2` tok/s, 0.44 rep) | 8/9, **9.1 s/task** (`maya-ik2`, 0.0 rep) · **9/9, 15.5 s** (`b13559`) | 9/9, 18.5 s/task (`77.6` tok/s, 0.22 rep) | 9/9, 19.5 s/task (`175.6s`, `-ub 512 32K`) | **9/9, 7.2 s/task** (`65.1s`, **4.78×** vs `b13559`) |
| **HumanEval (`max=16384`)** | **162/164 (98.8 %)** `off`, **582.9 wall (`82.8s`!, `conc=8`)** | **162/164 (98.8 %)** `low`, `224.2` wall (`517.9s`, `b13559`) · `159/164` (`557.0s`, `maya-ik2`) | **160/164 (97.6 %)** `off`, `289.0` wall (`358.2s`, `conc=8`) | 156/164 (95.1 %) `low`, `93.2` wall (`1,579s`, `conc=1`) | **159/164 (97.0 %)** `b13559` (`1,432s`) · **157/164 (95.7 %)** `Strata+DF2` (**`269.7s`, 5.31×!**) |

> **Headlines:**
> 1. **`Gemma 4 26B-A4B-it` (`UD-Q4_K_XL` + `MTP n_max=8`)** sets a **new 1× RTX 3090 all-around record**: **`162/164 (98.8 %)` HumanEval in just `82.8 s` (`582.9 tok/s` agg wall, 100/100 streak, `6.25×` faster than Inkling 2 Mini on `b13559`)**, **`791.2 tok/s` `@8` batch**, **`9/9` agents in `68.7 s`**, and `284.9 EN / 298.0 RU` honest decode.
> 2. **`Inkling 2 Mini` on `Project Maya (maya-ik2)`** with pinned 384M `dspark` + `IK2_DRAFT_VOCAB` doubles `llama.cpp b13559` speed: **`302.0 EN / 210.7 RU` (`2.07× / 1.80×`)**, **`452.7` B-tree (`2.11×`)**, **`2,140 / 115.8` @107.7K (`1.92× / 1.73×`)**.
> 3. **`Qwen3.8-Flash-Next` (88 GB, 125B MoE) on `Strata feat/looped-qwen4exp + DFlash2`** crushes `llama.cpp b13559`: **`168.2 EN / 178.6 RU` (`2.20× / 2.30×`)**, **`3,652` prefill @104K (`10.4×`)**, **`109.1` decode @104K (`2.38×`)**, **`9/9` agents in `65.1 s` (`4.78×`)**, and **`157/164` HE in `269.7 s` (`5.31×`)**.

---

## Before → After Engine Upgrades

### 1. `Qwen3.8-Flash-Next-UD-IQ4_XS` (88 GB, 128K context, 1× RTX 3090)

| Setup | `short_code` (EN / RU) | `btree` | `club` T=.6 / T=0 | `realdepth` (~104K) | `agent_serial` | HumanEval `off` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `llama.cpp b13559` (`nc=35 -lm none`, `q8_0`) | `76.3` / `77.7` | `49.7` (`True`) | `47.2/48.9` · `49.2/49.1` | `350 / 45.8` | `9/9`, `34.4 s` | `159/164` (`1,432.0 s`, `conc=4`) |
| `Strata-qwen4exp` `nodraft` (`--spec 2`, `int8`) | `94.7` / `97.9` | `113.4` (`True`) | `90.4/93.3` · `90.8/92.3` | **`3,655 / 87.3`** | `8/9`, `110.3 s` (`12.3 s`) | `157/164` (`316.4 s`, `conc=1`) |
| **`Strata-qwen4exp` + `DFlash2` `conf=0.80`** | **`168.2` / `178.6`** | **`172.7` (`True`)** | **`124.6/171.1` · `126.3/172.5`** | **`3,652 / 109.1`** | **`9/9`, `65.1 s` (`7.2 s`)** | **`157/164` (`269.7 s`, `conc=1`)** |

`DFlash2` confidence sweep (`qwen3.8-flash-next-dflash2.q4_0-selq4.pack`, 339.7 MB, SHA `4a42b982…`, `--spec 6`, `--ple-io ram`, 6,638 VRAM expert slots):
- `conf=0.35`: `157.2 EN / 172.5 RU` (`low`: `154.8 / 157.0`)
- `conf=0.50`: `168.0 EN /` **`181.5 RU`** (`low`: `161.3 / 163.8`)
- `conf=0.70`: `168.1 EN / 172.0 RU` (peak `183.4`, `low`: `161.2 / 171.9`)
- **`conf=0.80` (winner)**: **`168.2 EN / 178.6 RU`** (`low`: `162.3 / 171.3`, `88.6 %` accept, `58–68 ms` TTFT)

> **Pitfall:** `Strata`'s `terminal/serve/server.py` (`drafting.apply()`) silently strips `--draft dflash2` unless `"drafting": "dflash2"`, `"args_written": []`, and `"user_args"` are set in the JSON config (otherwise it falls back to suffix drafting at `94.4 tok/s`).

### 2. `Inkling 2 Mini` (`UD-Q4_K_XL`, 128K context, 1× RTX 3090)

| Setup | `short_code` (EN / RU) | `btree` | `club` T=.6 / T=0 | `realdepth` (~108K) | `agent_serial` | HumanEval (`max=16384`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `b13559` `dspark n_max=3`, `low` (`q8_0`) | `146.0` / `117.0` | `214.3` (`16K` cap, `False`) | `83.6/114.4` · `82.5/114.7` | `1,114 / 67.0` | **`9/9`, `15.5 s`** | **`162/164 (98.8 %)`** (`517.9 s`, `conc=8`) |
| `b13559` `dspark n_max=3`, `none` *(GGUF bug)* | `104.8` / `97.5` (`rlen=2088`) | `218.7` (`15,039`, `True`) | — | — | `8/9`, `182.4 s` (`21,076` tok) | `159/164 (97.0 %)` (`921.8 s`, `223,864` tok) |
| `maya-ik2` `--parallel 4` (no draft, `FP8`) | `116.7` / `116.5` (`none`: `116.4`, `rlen=0`) | `164.2` (`13,882`, `True`) | `115.3/116.2` · `115.7/116.6` | *(HTTP 400: 32K/slot)* | `8/9`, `142.2 s` (`0.0` rep) | `low`: `159/164` (`629.3 s`) · `none`: `147/164` (`187.5 s`) |
| **`maya-ik2` + pinned `dspark` + `IK2_DRAFT_VOCAB`** | **`302.0` / `210.7`** `low` (`291.9/283.9` `none`) | **`452.7` (`13,882`, `True`)** | **`144.5/195.2` · `147.6/190.1`** | **`2,140 / 115.8`** | `8/9`, **`81.8 s` (`9.1 s` e2e)** | `low`: `159/164` (`557.0 s`, `conc=1`) · `none`: `147/164` (**`145.9 s`**, `301.2` mean) |

> **Two key findings:**
> 1. `unsloth`'s newer 481 MB `dspark-Inkling-2-Mini-Q8_0.gguf` omits `dspark_hidden_out.weight` and is rejected by `maya-ik2`. Fetching Maya's pinned 384 MB revision (`peasantsmith/Inkling-2-Mini-Maya-GGUF`, SHA `2ec78510…`) unlocked `302.0 tok/s`.
> 2. On `b13559`, the converted GGUF chat template turns `reasoning_effort="none"` into verbose thinking (`1.93×` tokens). On `maya-ik2`, official `tools/ik2/chat_template.jinja` gives true `rlen=0` (`145.9 s` HE, `-9.2 pp`). Under `low`, `maya-ik2` (`IK2_KV=fp8`) loses 3 tasks vs `b13559 q8_0` (`159` vs `162`) — matching `INKLING2.md` §6.1's warning about FP8 KV sensitivity on Inkling's router.

### 3. `NemoChonk-Nano-95B-A7B-Preview` — `chonk.cpp v1.2.2` `--ubatch 512` & `32K` Sweep

| Config | GPU Cache | `short_code` (EN / RU) | `btree` | `club` T=.6 / T=0 | `batch 1/4/8` | `realdepth` | `agent_serial` |
| :--- | ---: | :--- | :--- | :--- | :--- | :--- | :--- |
| `llama.cpp b13559` (`-cmoe -lm none`, 32K) | — (`6.1 GiB`) | `54.0` / — | — | — | — | — | — |
| `chonk -ub 4096 -c 16384 -np 1` | `12,572 MiB` (27 %) | `95.6` / `102.8` | `318.8` (`True`) | `83.0/90.0` · `74.0/93.9` | `86.0 / 96.3 / 96.3` | **`1,607 / 81.2`** (`@12.3K`) | `9/9`, `19.7 s` |
| **`chonk -ub 512 -c 16384 -np 1`** | **`13,738 MiB` (30 %)** | **`99.4` (+4.0 %) / `107.6` (+4.7 %)** | — | — | — | — | — |
| **`chonk -ub 512 -c 32768 -np 1`** | `13,058 MiB` (28 %) | `97.5` / `104.6` | **`327.9` (`True`)** | **`85.7/93.0` · `76.1/96.9`** | `87.4 / 98.3 / 98.4` | `455 / 78.4` (`@21.7K`) | **`9/9`, `19.5 s`** (`175.6 s`) |
| **`chonk -ub 512 -c 32768 -np 4`** | `12,707 MiB` (27 %) | `96.4` / `103.4` | — | — | `77.5 /` **`125.5 / 134.9`** | — | — |

> **Clear trade-off:** `--ubatch 512` frees **`+1,166 MiB`** of VRAM expert cache (`+4–5 %` decode, enables `32K` and `-np 4` **`134.9 tok/s` batch**, `+40 %`), but slows long-prompt prefill from **`1,607 → 455 tok/s`**. Keep `-ub 4096` for RAG/long-prompt workloads; use `-ub 512` for short-prompt coding & concurrent `-np 4` serving.

---

## Config Sweeps

### `Gemma 4 26B-A4B-it` — `MTP` Sweep & Thinking Controls (`128K q8_0 -np 8 -kvu`, `llama.cpp b13559`)

Thinking control check:
- `{"enable_thinking": false}` → **true `rlen=0`**, `comp=4` (`off` mode used for all probes)
- `{"reasoning_effort": "none"}` / `{"reasoning_effort": "low"}` / `{}` → ignored (`rlen=311`, `comp=191`)

| Config | GPU 1 VRAM | EN LRU (`predicted_per_second`) | RU LRU | Draft Acceptance (EN / RU) |
| :--- | ---: | ---: | ---: | :--- |
| No drafter (baseline) | `19,515 MiB` | `134.9 tok/s` | `134.5 tok/s` | `0/0` |
| Embedded `--spec-type draft-mtp` | — | failed | — | model lacks embedded MTP |
| `mtp n_max=2` (`-md ... -ngld 99`) | `19,945 MiB` | `234.8 tok/s` | `238.5 tok/s` | `389/420` (92.6 %) · `393/412` (95.4 %) |
| `mtp n_max=3` | `19,945 MiB` | `258.6 tok/s` | `261.2 tok/s` | `438/482` (90.9 %) · `440/475` (92.6 %) |
| `mtp n_max=4` | `19,945 MiB` | `263.0 tok/s` | `271.6 tok/s` | `463/542` (85.4 %) · `468/521` (89.8 %) |
| **`mtp n_max=8` (winner)** | **`19,945 MiB`** | **`284.9 tok/s` (+111 %)** | **`298.0 tok/s` (+122 %)** | `508/724` (70.2 %) · `513/687` (74.7 %) |

### `Inkling 2 Mini` — `dspark` Acceptance Cliff (`128K q8_0`, `llama.cpp b13559`, EN LRU)

| Config | Decode (`predicted_per_second`) | Draft Acceptance | Wall (500 tok) |
| :--- | ---: | ---: | ---: |
| No drafter (baseline) | `90.5 tok/s` | `0/0` | `5.56 s` |
| `dspark n_max=2` | `137.1 tok/s` | `316/364` (86.8 %) | `3.68 s` |
| **`dspark n_max=3` (winner)** | **`146.0 tok/s` (+61.3 %)** | `353/435` (81.1 %) | **`3.47 s`** |
| `dspark n_max=4` | `87.5 tok/s` (slower!) | `283/859` (32.9 %) | `5.77 s` |
| `dspark n_max=4/8 --spec-draft-p-min 0.5` | `89.7 tok/s` | `0/0` (disabled) | `5.61 s` |

## Reproducing the Winning Configs

```bash
# Gemma 4 26B-A4B-it (1x RTX 3090, 128K q8_0, MTP n_max=8 — 162/164 HE in 82.8 s)
llama-server -m gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf \
  -ngl 99 -fa on -c 131072 -ctk q8_0 -ctv q8_0 -np 8 -kvu \
  --spec-type draft-mtp -md mtp-gemma-4-26B-A4B-it.gguf -ngld 99 --spec-draft-n-max 8

# Inkling 2 Mini on Project Maya (maya-ik2, 302.0 EN / 210.7 RU, 128K FP8)
# Requires pinned 384M dspark from peasantsmith/Inkling-2-Mini-Maya-GGUF (SHA 2ec78510...)
# Omit --parallel for single-stream DSpark ON; set IK2_WARM & IK2_DRAFT_VOCAB in cfg["env"]
python serve/server.py --engine maya --config ik2-maya-dspark.json --port 8092

# Qwen3.8-Flash-Next (88 GB) on Strata feat/looped-qwen4exp + DFlash2 (168.2/178.6, 3,652 prefill)
# Pack once with: python terminal/tools/iq_pack.py --gguf ...-00001-of-00004.gguf --out pack --compat-bf16
# Set "drafting": "dflash2", "args_written": [], and "user_args" in cfg.json
python terminal/serve/server.py --engine strata --config q38fn-dflash2-c08.json --port 8092

# NemoChonk-Nano-95B-A7B-Preview (chonk.cpp v1.2.2, 32K -ub 512)
scripts/run_chonk.sh \
  -m NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4.gguf \
  -md mtp-NemoChonk-Nano-Q3Kout-Q2Kexp.gguf \
  --vram-tier 24GB -ub 512 -c 32768 -np 1   # or -np 4 for 134.9 tok/s @8 batch
```
