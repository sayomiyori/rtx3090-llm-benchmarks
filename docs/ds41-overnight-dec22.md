# DeepSeek-V4.1-Flash-1214 overnight on 3× RTX 3090

The December 22–23, 2026 overnight pipeline finished at **02:48 MSK**. NInfer-all completed the extended suite, llamAmpere completed screening, and llama.cpp stopped during model loading.

| Probe | Maya v1.2.35 TP3 p8 | NInfer-all 2026-12-22.2 TP3 | llamAmpere v0.9.2.2 | llama.cpp b13598 |
|---|---:|---:|---:|---|
| Short code `off`, decode tok/s | **144.2** | 120.4 | 22.7 | Startup OOM |
| Batch `low`, aggregate tok/s, 1 / 4 / 8 | 92.7 / **142.5** / 153.2 | **97.7** / 123.9 / **156.7** | 20.5 / 43.9 / 68.2 | — |
| Real-text prompt, ~83.6K, client prefill / decode tok/s | **2,992 / 73.1** (`off`) | 1,492 / 66.6 (`low`) | 126 / 13.8 (`low`) | — |
| Real-text request wall time | **32.1 s** | 60.6 s | 685.7 s | — |
| Panel | 7/7 | 7/7 | 6/7 | — |
| HumanEval `off` | **161/164**, **291.9 s** | 159/164, 369.6 s | — | — |
| HumanEval `low` | 159/164, 1,527.7 s | **162/164**, **1,228.8 s** | — | — |

Maya speed rows use the DSpark and full BAR1 P2P configuration (`reserve=1700`, 8 slots), and its panel and HumanEval scores come from the earlier TP3 baseline suite. NInfer-all used WaveCut IQ2_XXS with IQ4_NL Engram in RAM. The two GGUF engines used Unsloth UD-IQ1_S with Q8_0 DSpark and attempted layer split. Maya used Maya-XS. Weight packs differ, and the long-context comparison includes the requested effort difference.

- **NInfer-all** was close to Maya in eight-stream aggregate throughput and had the best HumanEval `low` result. Maya was faster on short code, four-stream batch and the long-context request. NInfer-all's `385.3 tok/s` client figure for `short_code low` includes all completion tokens in the time measured after visible answer output began. Actual server decode was **97.2–106.5 tok/s** for those requests.
- **llamAmpere** offloaded routed experts to host RAM and allocated 35,169 MiB of GPU expert cache. It did not reach the 35 tok/s screening threshold, so the extended suite was skipped.
- **llama.cpp** hit two configuration failures. Its fitter rejected `-kvu`. Its server logged that `-ngl 99` prevented auto-fitting, then failed to allocate 37,534 MiB on CUDA0. Performance was unmeasured.

[Sanitized log excerpts](../results/ds41-dec22/overnight/) · [December 23 GGUF timeline and expert transfers](ds41-gguf-dec23.md) · [Earlier Maya and ReBAR results](ds41-maya1235-rebar-p2p-dec22.md) · [Full overnight report and probes](https://github.com/sayomiyori/3x3090-moe-flash-lab/blob/main/results/ds4_dec22/overnight/README.md)

The [December 24 retest](ds41-llama-fit-dec24.md) measured llama.cpp b13598 with the corrected profile.
