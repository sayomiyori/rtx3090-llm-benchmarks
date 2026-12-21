# Extended 1× RTX 3090 Models (Dec 21, 2026)

Four additional open-weight models selected via `/last30days` (Nov 21–Dec 21, 2026) and existing local weights were benchmarked head-to-head on **1× NVIDIA RTX 3090 (24 GiB, `sm_86`, stock `0 MHz`)** + **AMD EPYC 7543** + **503 GiB RAM**.

All raw sanitized logs live in [`results/new-models-dec21/`](../results/new-models-dec21/).

## Head-to-Head Summary (1× RTX 3090, Stock `0 MHz`)

| Metric | **Inkling 2 Mini** (26.4B looping MoE, Apache 2.0) | **Qwen3.8-27B** (27B dense, Apache 2.0) | **NemoChonk-Nano-95B** (95.2B MoE / 6.7B active) | **Qwen3.8-Flash-Next** (125B `qwen4exp` / 6B active) |
| :--- | :--- | :--- | :--- | :--- |
| Engine & Weights | `llama.cpp b13559` + `UD-Q4_K_XL` (17.6 GB) + `dspark Q8_0` (`n_max=3`) | `llama.cpp b13559` + `UD-Q5_K_M` (19 GB) + embedded `draft-mtp` | **`chonk.cpp v1.2.2`** + `Q8_0-MXFP4` (50 GB) + `MTP-2` (1.8 GB) | `llama.cpp b13559` + `UD-IQ4_XS` (88 GB), `--n-cpu-moe 35` |
| Context / KV / VRAM | `128K` `q8_0` (`-np 8 -kvu`), `21.9 GiB` | `64K` `q8_0` (`-np 8 -kvu`), `22.8 GiB` | `16K` `q8_0` (`-np 1`, 12.6 GiB cache), `21.1 GiB` | `128K` `q8_0` (`-np 8 -kvu`), `23.9 GiB` |
| `short_code` (honest `timings`) | **117.0** (RU) / **146.0** (EN) tok/s | **103.0** tok/s (`91.1 %` MTP accept) | **102.8** (RU) / **95.6** (EN) tok/s (**1.77×** vs `54.0`) | 76.3 (`off` & `low`, `78.6` @64K `nc=34`) |
| `btree` | 214.3 (`out=16384` cap, `False`, 10 cls) | 103.3 (`True`, 10 cls, `out=9934`) | **318.8** (`True`, 10 cls, `out=10537`, `ttft=71.55s`) | 49.7 (`True`, 10 cls, `out=9143`) |
| `club` T=0.6 (narr / code) | **83.6 / 114.4** | 70.3 / 84.0 | 83.0 / 90.0 | 47.2 / 48.9 |
| `club` T=0 (narr / code) | **82.5 / 114.7** | 75.3 / 87.0 | 74.0 / 93.9 | 49.2 / 49.1 |
| `batch 1 / 4 / 8` (agg, 0 err) | 102.7 / 181.9 / 249.9 | 82.7 / **227.5 / 299.3** | 86.0 / 96.3 / 96.3 (1-slot) | 44.4 / 77.3 / 95.3 |
| `panel` (7 strict checks) | 6/7 (`11.08s`, fail: `catalog`) | 5/7 (`11.39s`, fail: `tool`, `catalog`) | **7/7** (`10.53s`, 0 fails!) | 6/7 (`18.86s`, fail: `catalog`) |
| `refusal` (10 prompts, `MAX=8192`) | **0/10** | **0/10** | **0/10** | **0/10** |
| `realdepth` prefill / decode | 1,114 / 67.0 (`@107,667`) | 1,109 / 72.7 (`@51,521`) | **1,607 / 81.2** (`@12,266`) | 350 / 45.8 (`@104,132`) |
| `agent_loop` serial (9 tasks) | **9/9, 15.5 s/task** (`108.2` tok/s, **0.11** repairs) | 9/9, 18.5 s/task (`77.6` tok/s, 0.22 repairs) | 9/9, 19.7 s/task (`74.5` tok/s, 0.22 repairs) | 9/9, 34.4 s/task (`37.3` tok/s, 0.22 repairs) |
| **HumanEval (`max=16384`)** | **162/164 (98.8 %)** `low`, `224.2` wall (`517.9s`, `conc=8`) | **160/164 (97.6 %)** `off`, **289.0** wall (`358.2s`, `conc=8`) | 156/164 (95.1 %) `low`, `93.2` wall (`1,579s`, `conc=1`) | 159/164 (97.0 %) `off`, `60.7` wall (`1,432s`, `conc=4`) |

> **Key takeaway:** **`Inkling 2 Mini` (`dspark n_max=3`) hits `162/164 (98.8 %)` on HumanEval — tying 748B `DeepSeek-V4.1-Flash-1214` on a single 24 GiB RTX 3090** (140/140 streak through task #140!). Meanwhile `Qwen3.8-27B` delivers `160/164 (97.6 %)` at `289.0 tok/s` HE wall with 91.1 % embedded MTP acceptance, and `NemoChonk-Nano-95B` on `chonk.cpp v1.2.2` hits a flawless `7/7` panel at `1.77×` over stock `llama.cpp b13559`.

## Config Sweeps & Honest Timings

### 1. Inkling 2 Mini — `dspark` Acceptance Cliff (`128K q8_0`, EN LRU, honest `timings`)

| Config | Decode (`predicted_per_second`) | Draft Acceptance | Wall (500 tok) |
|---|---:|---:|---:|
| No drafter (baseline) | 90.5 tok/s | 0/0 | 5.56 s |
| `dspark n_max=2` | 137.1 tok/s | 316/364 (86.8 %) | 3.68 s |
| **`dspark n_max=3` (winner)** | **146.0 tok/s (+61.3 %)** | 353/435 (81.1 %) | **3.47 s** |
| `dspark n_max=4` | 87.5 tok/s (slower!) | 283/859 (32.9 %) | 5.77 s |
| `dspark n_max=4/8 --spec-draft-p-min 0.5` | 89.7 tok/s | 0/0 (disabled) | 5.61 s |

Note: `short_code.py` initially printed a bogus `625.8 tok/s` for `dspark n_max=8` because it ignored `reasoning_content` tokens when measuring TTFT. Server `timings` showed `n_max=8` actually accepted only `173/870` (19.9 %) and ran at `65.0–88.9 tok/s`. Those two raw files were excluded from `results/new-models-dec21/`.

### 2. Qwen3.8-Flash-Next (`qwen4exp`) — `--n-cpu-moe` Sweep (`llama.cpp b13559`, 64K–128K `q8_0`)

| Config | GPU 1 VRAM | `short_code` |
|---|---:|---:|
| `--n-cpu-moe 42` (64K mmap) | 13,503 MiB | 72.1 tok/s |
| `--n-cpu-moe 38` (64K mmap) | 18,153 MiB | 75.2 tok/s |
| `--n-cpu-moe 36` (64K mmap) | 20,715 MiB | 63.8 tok/s |
| `--n-cpu-moe 34` (64K `--load-mode none`) | 23,395 MiB | **78.6 tok/s** |
| `--n-cpu-moe 34 -t 32` / `-t 16` | 23,395 MiB | 73.2 / 65.1 tok/s |
| **`--n-cpu-moe 35` (128K `--load-mode none`, winner)** | **23,133 MiB** | **77.7 tok/s** (`76.3` w/ `-np 8`) |
| `--n-cpu-moe 32` (64K) | OOM | failed (`cudaMalloc` KV) |

### 3. NemoChonk-Nano-95B — `chonk.cpp v1.2.2` vs `llama.cpp b13559` (1× RTX 3090)

| Engine | GPU 1 VRAM | EN LRU (`predicted_per_second`) | RU LRU | Draft Acceptance |
|---|---:|---:|---:|---:|
| `llama.cpp b13559` (`-cmoe -lm none`, 32K) | 6,083 MiB | 54.0 tok/s | - | 0/0 |
| **`chonk.cpp v1.2.2`** (`--moe-cache-fit`, `MTP-2`, 16K) | 21,117 MiB | **95.6 tok/s (1.77×)** | **102.8 tok/s** | 305/588 (EN) · 325/547 (RU) |

## Reproducing the Winning Configs

```bash
# Inkling 2 Mini (1x RTX 3090, 128K q8_0, dspark n_max=3)
llama-server -m Inkling-2-Mini-UD-Q4_K_XL.gguf \
  -ngl 99 -fa on -c 131072 -ctk q8_0 -ctv q8_0 -np 8 -kvu \
  --spec-type draft-dspark -md dspark-Inkling-2-Mini-Q8_0.gguf \
  -ngld 99 --spec-draft-n-max 3

# Qwen3.8-27B (1x RTX 3090, 64K q8_0, embedded MTP)
llama-server -m Qwen3.8-27B-UD-Q5_K_M.gguf \
  -ngl 99 -fa on -c 65536 -ctk q8_0 -ctv q8_0 -np 8 -kvu \
  --spec-type draft-mtp

# NemoChonk-Nano-95B-A7B-Preview (chonk.cpp v1.2.2, 1x RTX 3090 + 64+ GB RAM)
scripts/run_chonk.sh \
  -m NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4.gguf \
  -md mtp-NemoChonk-Nano-Q3Kout-Q2Kexp.gguf \
  --vram-tier 24GB

# Qwen3.8-Flash-Next (1x RTX 3090 + 128+ GB RAM, 128K q8_0)
llama-server -m Qwen3.8-Flash-Next-UD-IQ4_XS-00001-of-00004.gguf \
  -ngl 99 -fa on -c 131072 -ctk q8_0 -ctv q8_0 -np 8 -kvu \
  -ot "per_layer_token_embd.weight=CPU" --n-cpu-moe 35 --load-mode none
```
