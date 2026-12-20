# Methodology

Every headline number in this hub comes from one physical rig and one stdlib Python harness (`bench/`).

## Hardware

| Component | Specification |
|---|---|
| GPUs | 3× NVIDIA RTX 3090 24 GiB (`sm_86`, 350 W TDP, 32 GiB Resizable BAR) |
| Interconnect | PCIe 4.0 ×16 (**no NVLink**). GPU0↔GPU1 via `PHB`, GPU2 via `NODE` (NUMA 0). Permanent bare-metal BAR1 P2P (`gpu-unlock` + `nvidia-open-p2p` DKMS + ACS off) achieves **26.37 GB/s** (`OK` 6/6 pairs) |
| CPU / RAM | AMD EPYC 7543 (64 threads) / 503 GiB DDR4 |
| OS / Driver | Ubuntu 24.04.5 (kernel 6.8.0-151), NVIDIA 580.196.07, CUDA 12.8–13.5 |

Stock clocks (0 MHz offset) are the default everywhere. Reversible GDDR6X `+1000 MHz` (`10,501 MHz`) OC runs are explicitly labeled `OC`.

## Fair Comparison Rules

1. **HumanEval token budget:** All cross-model reasoning-effort sweeps use **`--max-tokens 16384`** (`python -I` isolated execution, `pass@1`). Earlier 1,024-token truncated runs are never mixed into the frontier chart.
2. **Honest decode timing:** On streaming endpoints without reasoning buffering, `decode = tokens / (wall - ttft)`. On `maya-ds4` (which buffers `content` after `reasoning_content`), `short_code.py`, `panel.py`, and `needle.py` rates are flagged as inflated; cross-model charts use `batch[1]`, `club_probe` (`wall_tps`), `realdepth`, `HumanEval agg_wall_tps`, or `enable_thinking=false`.
3. **Refusal battery:** `bench/refusal.py` uses **`MAX_TOKENS=8192`** so reasoning models don't return empty answers counted as false refusals.
4. **Long context (`realdepth_probe.py`):** Fixed to trigger TTFT on first `content` OR `reasoning_content` delta. Uses real technical markdown docs (~91K–104K tokens).
5. **Agent loop:** 9 realistic multi-file coding/bugfix tasks (`bench/agent_tasks/`), tested both serial (`--parallel 1`) and concurrent (`--parallel 4`).
