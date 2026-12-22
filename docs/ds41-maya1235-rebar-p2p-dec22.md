# 2026-12-22: Permanent ReBAR 3x 32 GiB, Direct BAR1 P2P (52.1 GB/s), Project Maya v1.2.35 & seppia v0.8.2

Summary logs: [`results/ds41-dec22/`](../results/ds41-dec22/).
Full sibling logs: [`3x3090-moe-flash-lab`](https://github.com/sayomiyori/3x3090-moe-flash-lab) (DeepSeek-V4.1-Flash-1214) and [`qwen4-35b-a3b-lab` Stage 33](https://github.com/sayomiyori/qwen4-35b-a3b-lab/blob/main/docs/stages.md) (Qwen4-35B-A3B).

## 1. Hardware Fix: Permanent 32 GiB BAR1 on All 3 RTX 3090s + ACS Fix

- **Root cause:** GPU 1 (`0000:82:00.0`) was stuck at `256 MiB` BAR1 via its active VBIOS bank, and GPU 2 root port had an ACS script typo (`0000:c0:01.1` instead of `0000:c0:03.1`).
- **Fix:** Installed `Cinderella-Man/geforce-bar1-resize` (commit `0fe3e4b2`, `--layout off --driver-option off --enable --yes`) preserving static BAR1 for `nvidia-open-p2p` `580.196.07`, patched ACS root port to `0000:c0:03.1`, and set `memlock unlimited`.
- **Verification:** All 3 GPUs report **`32,768 MiB` BAR1** post-reboot; `owner_verify --peer` **6/6 PASS** (`guard_errors=0`, clean `dmesg`).
- **`p2pBandwidthLatencyTest` ([`p2p_bw_3x3090_rebar.txt`](../results/ds41-dec22/p2p_bw_3x3090_rebar.txt)):**
  - Unidirectional P2P Writes: **`26.30–26.40 GB/s`** (vs `11.26–11.77 GB/s` disabled, **~2.3×**).
  - Bidirectional P2P Writes: **`51.96–52.14 GB/s`** on all pairs incl. cross-root `0-2` / `1-2` (vs `14.92–16.55 GB/s` disabled, **~3.2–3.5×**).
  - GPU-to-GPU latency: **`1.03–1.06 us`** (vs `11.44–16.02 us` disabled, **11–15× lower**); CPU-to-GPU `1.87–2.02 us`.

## 2. DeepSeek-V4.1-Flash-1214 (`Maya-XS`) on Project Maya v1.2.35 (`51748ca0ee99`, `3× RTX 3090 TP3`)

- **Baseline `p8`** (`DS4_TP_UNEVEN_HEADS=1`, `MAYA_DS4_TP_GGUF_UNEVEN=1`):
  - `short_code off`: **148.6 tok/s** (`125.7–168.1`)
  - `realdepth @102K`: **3,314 / 80.8 tok/s** (`34.5 s`)
  - `batch 1/4/8`: **130.5 / 136.1 / 142.9** (DSpark OFF: `60.0 / 149.1 / `**`182.2`**)
  - `club` T=0.6: `83.4 / 114.6`; T=0: `88.4 / 125.8`; `long_gen`: `81.3`; `refusal`: `0/10` (`low`/`high`)
  - `agent_loop`: serial **9/9 (`210.9 s`, `70.0 tok/s`)**, p4 **9/9 (`189.1 s`, `79.0 tok/s`, `0.11` repairs)**
  - `HumanEval off`: **161/164 (98.2 %, `291.9 s`)**; `HumanEval low`: **159/164 (97.0 %, `1,527.7 s`)**
- **Acceleration hypotheses (`H1–H6`) & `DS4_AR_P2P=1`:**
  - Rejected: `H1` (`ARENA_THP=1` + `ENGRAM_CACHE=16G`, `146.5`, slower RAM copy), `H2` (`DS4_DSPARK_CHAIN=1`, `148.4`), `H4` (`DS4_FLOW_TP=1`, prefill `-36.7 %` to `2,099`).
  - Accepted: `H3/H6 p8` (`MAYA_DS4_DRAFT_COST=1`): `batch @8` **`150.8–151.8`**, `club` T=0 `90.5 / 128.7`. `H5/H6 p1` (`--parallel 1 --vision off`): **`155.2–157.9`** `short_code off` (`175.6` peak), `realdepth @102K` **`3,445–3,452 / 81.6`**.
  - **`DS4_AR_P2P=1` + `MAYA_DS4_PEER_VMM=1` (`reserve=600`, `340.9 MB` GPU 0 / `960 MiB` host-mapped):** `p8` **`batch @8` `154.5`** (+8.1 % vs baseline), `club` T=0 **`93.7 / 132.8`** (+6.0 % / +5.6 %); `p1` `short_code off` **`156.9`**, `club` T=0.6 `88.9 / 121.9`.
  - **`DS4_AR_P2P=1` full-VRAM (`reserve=1700`, `1,347.5 MB` GPU 0, `0` host-mapped):** `p1` `short_code off` `151.2` (**`174.8` peak**), `realdepth @83.6K` **`2,972 / 84.5`** (`31.7 s`); `p8` `batch @8` `153.2`, `realdepth @83.6K` `2,992 / 73.1` (-690 experts/GPU in VRAM vs `reserve=600`).

## 3. Qwen4-35B-A3B (`GPU 0`, `UD-IQ4_XS`, `kv=seal2`, `512K`): `seppia v0.8.2` (`ddf065c`, CUDA 13.4)

- Upgraded live `seppia-brain.service` from `seppia v0.6.4` (`cu132`, `l2_hints=OFF`, `moe_mma=OFF`) to **`seppia-src ddf065c` (`v0.8.2` + CUDA 13.4, `l2_hints=ON`, `moe_mma=ON`, `mega_graph=ON`, PR #507, `40/40` layers in VRAM)**.
- **`Tree-DFlash2 int8 (T<=8) + Suffix` (deployed):** code **`514.8 / 469.8 tok/s`** (**+17.3 %** vs `v0.6.4` `438.8 / 437.6`), `40K` think (`42,012` tok) **`242.0` cold / `246.1` warm `parked`** (`ttft 4.21 s / 0.27 s`), short RU think `228.2 / 225.6`, **`22.02 GiB`** VRAM.
- Note: prebuilt `seppia-v0.8.2/bin/seppia` auto-offloaded 6/40 MoE layers to host RAM and downgraded `dflash2` to `int4` (`22.89 GiB`, `accept=0.82` on think, `2.29` on code); `seppia-src` kept all 40/40 resident with `int8` drafter.
- GPU 0 runtime power limit set to `320 W` (`1,965 MHz`, `56 °C` post-probe; resets to `350 W` on reboot).

## 4. Queued Overnight Runs (In Progress)

- `NInfer-all 2026-12-22.2` (`DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS` + `Engram IQ4_NL`), `llama.cpp b13598`, and `llamAmpere v0.9.2.2` (`Unsloth UD-IQ1_S` + `DSpark`) are queued in `overnight_ds4_pipeline.sh` (`dunkman/Basalt-Ampere v0.10.0-ampere.1` also installed).
