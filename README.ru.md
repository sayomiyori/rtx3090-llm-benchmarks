<div align="center">

<img src="assets/hero-banner.svg" alt="rtx3090-llm-benchmarks — Qwen4, Glimmer 1.5, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1214 на 1x-3x RTX 3090" width="100%" />

<p>
  <a href="README.md"><img src="https://img.shields.io/badge/LANG-English-3A262B?style=flat-square&labelColor=140F11" alt="English" /></a>
  <img src="https://img.shields.io/badge/LANG-%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-DC2626?style=flat-square&labelColor=140F11" alt="Русский" />
  <a href="https://sayomiyori.github.io/rtx3090-llm-benchmarks/"><img src="https://img.shields.io/badge/LIVE-Interactive%20Dashboard-DC2626?style=flat-square&logo=githubpages&logoColor=F4EEEC&labelColor=140F11" alt="Интерактивный дашборд" /></a>
  <a href="https://github.com/sayomiyori/rtx3090-llm-benchmarks/stargazers"><img src="https://img.shields.io/github/stars/sayomiyori/rtx3090-llm-benchmarks?style=flat-square&logo=github&logoColor=F4EEEC&color=F59E0B&labelColor=140F11" alt="GitHub Stars" /></a>
  <a href="llms.txt"><img src="https://img.shields.io/badge/AI-llms.txt-3A262B?style=flat-square&labelColor=140F11" alt="llms.txt" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-3A262B?style=flat-square&labelColor=140F11" alt="MIT License" /></a>
</p>

<p>
  <a href="assets/dashboard/badge-solo-speed.svg"><img src="assets/dashboard/badge-solo-speed.svg" alt="691.2 tok/s solo на 1x RTX 3090 (734.6 TP3 P2P)" width="32%" /></a>
  <a href="assets/dashboard/badge-fleet-batch.svg"><img src="assets/dashboard/badge-fleet-batch.svg" alt="4,038 tok/s агрегат на 48 потоках (4,441 OC)" width="32%" /></a>
  <a href="assets/dashboard/badge-humaneval.svg"><img src="assets/dashboard/badge-humaneval.svg" alt="98.8% HumanEval pass@1 (162/164) на DeepSeek-V4.1-Flash-1214" width="32%" /></a>
</p>

<p>
  <a href="assets/dashboard/badge-giant-moe.svg"><img src="assets/dashboard/badge-giant-moe.svg" alt="748B DeepSeek-V4.1-Flash-1214 на 2x RTX 3090 (97-118 tok/s)" width="32%" /></a>
  <a href="assets/dashboard/badge-context-1m.svg"><img src="assets/dashboard/badge-context-1m.svg" alt="1M контекст на Qwen4 seal2 KV (2/2 иголки)" width="32%" /></a>
  <a href="assets/dashboard/badge-speculative.svg"><img src="assets/dashboard/badge-speculative.svg" alt="Ускорение 6.7x от DFlash2 на Glimmer 1.5" width="32%" /></a>
</p>

</div>

---

**Опорный хаб бенчмарков локальных LLM на RTX 3090 — посмотри сюда до того, как крутить первый флаг.** Четыре открытые модели — **Qwen4-35B-A3B**, **Muse Glimmer 1.5 30B**, **GLM-5.3-Flash (321B-A18B)** и **DeepSeek-V4.1-Flash-1214 (748B)** — замерены в лоб на **1×, 2× и 3× NVIDIA RTX 3090 (24 GiB, `sm_86`, BAR1 P2P 26.37 GB/s, без NVLink)** + **AMD EPYC 7543** + **503 GiB RAM** на шести движках (`seppia`, `QEngine 2.2.0`, `Project Maya v1.2.32`, `llama.cpp b13413`, `Strata`, `vLLM 0.34.0`).

- **Интерактивный сайт с фильтрами:** [sayomiyori.github.io/rtx3090-llm-benchmarks](https://sayomiyori.github.io/rtx3090-llm-benchmarks/)
- **Машиночитаемые данные:** [`benchmarks/results.json`](benchmarks/results.json) · **Индекс для AI-агентов:** [`llms.txt`](llms.txt)
- **Честные правила:** рядом с каждой цифрой указаны число GPU, движок, веса, драфтер, уровень рассуждений, глубина контекста и способ подсчёта. Сток и обратимый разгон памяти `+1000 MHz` разделены. Все негативные результаты и отброшенные прогоны опубликованы открыто.

---

## Какую модель и движок ставить?

| Задача | Железо | Победитель | Ключевые цифры | Конфиг |
| :--- | :---: | :--- | :--- | :--- |
| **Самый быстрый кодинг и агенты** | 1× 3090 | **Qwen4-35B-A3B** | **691,2 tok/s** short (`807,2` hybrid edit), **3,4 с/задача** (9/9) | `seppia` `main` + DFlash2 (`int8` 262K / `seal2` 512K) |
| **Максимум HumanEval** | 2× 3090 | **DeepSeek-V4.1-Flash-1214** | **162/164 (98,8 %)** за 424 с, **97,0 tok/s** (`115,9` warm) | `maya-ds4` `tp2 uneven` + DSpark, `enable_thinking=false` |
| **Лучшее качество + формат на 1 карте** | 1× 3090 | **Muse Glimmer 1.5 30B** | **161/164 (98,2 %)** HE `low`, **7/7** `panel`, **372,5 tok/s** | `llama.cpp b13413` `UD-IQ4_XS` + `dflash2 n_max=16` `-kvu` |
| **Контекст 1M на одной карте** | 1× 3090 | **Qwen4-35B-A3B** | **974K–1 021K**, **136–166 tok/s**, 2/2 иголки, 20–23 GiB | `seppia` + **`seal2` KV** (`int8` падает на 1M) |
| **321B MoE на двух картах** | 2× 3090 | **GLM-5.3-Flash `Maya-S24`** | **69,3 tok/s** (+41 % к `Maya-M` 2×), **153/164** HE, префилл 2 088 | `maya` v1.2.32 MTP `--prefill 32768` |
| **748B MoE высокий батч** | 2× 3090 | **DeepSeek-V4.1-Flash-1214** | **117,8 tok/s** @8 (`109,0` с DSpark `tp2u`), **6/7** `panel`, 0/10 отказов | `maya-ds4` `tp1` **`--dspark none`** (или `tp2u` для solo) |
| **Максимум мультиагентного флота** | 3× 3090 | **Qwen4-35B-A3B** | **4 037,5 tok/s @48** (`4 441,0` OC), **734,6** solo TP3 P2P | `QEngine 2.2.0` `--replicas 3` (`B` INT4, 262K/карта) |

---

## Граница Парето

<p align="center">
  <img src="assets/dashboard/chart-4model-frontier.svg" alt="Граница Парето: HumanEval pass@1 против честной скорости декода" width="100%" />
</p>

## Сводная таблица по 4 моделям

| Метрика (`low`, 128K, если не указано иначе) | Qwen4-35B-A3B (1× `seppia` + DF2) | Glimmer 1.5 30B (1× `llama.cpp` + df2) | GLM-5.3-Flash (`Maya-M` 3× / `S24` 2×) | DeepSeek-V4.1-Flash-1214 (2× `tp2u`) |
| :--- | ---: | ---: | ---: | ---: |
| Архитектура | ~3B / 35B MoE | 30B dense | ~18B / 321B MoE | 748B MoE (`Maya-XS`) |
| `short_code` (честный wall) | **575,8** (`667,1` `off`) | 363,1 (`372,5` sweep) | 64,6 (`M`) / 67,0 (`S24` 2×) | 82,9 (`low` est) / **97,0** (`off`, 115,9 warm) |
| `batch` 1 / 4 / 8 (агрегат tok/s) | **469,2 / 487,2 / 487,8** | 157,3 / 286,8 / 323,2 | 56,8 / 89,5 / 95,5 (`M` 3×) | 91,5 / 99,7 / 109,0 (`tp2u`) · **117,8 @8** (`dspark none`) |
| `realdepth` префилл / декод (~91–104K) | **6 851 / 411,7** | 1 267 / 70,3 | 2 378 / 64,5 (`M` 3×) | 1 649 / 63,5 (3× `tp1`: 2 032 / 68,9) |
| `club` T=0,6 эссе / код | **252,0 / 405,2** | 71,1 / 132,3 | 63,3 / 74,8 (`M` DF2) | 69,0 / 87,9 |
| `club` T=0 эссе / код | **314,2 / 474,1** | 67,2 / 126,0 | 63,9 / 75,5 (`M` DF2) | 69,1 / 92,3 |
| `long_gen` (1 500 ток., русский) | **236,9** | 57,7 | 60,3 (`M` MTP) | 58,2 |
| `panel` (7 проверок формата) | 5/7 | **7/7** | 3/7 (утечка `<\|user\|>`) | 6/7 (`catalog` не выдумывал) |
| `agent_loop` serial (9 задач) | **9/9, 3,4 с/задача** | 9/9, 7,8 с/задача | 9/9, 15,5 с/задача (`M` DF2) | 9/9, 47,7 с/задача (0,11 ремонта) |
| `agent_loop` p4 (pass, tok/s) | **9/9, 331,2** | 9/9, 126,8 | 9/9, 38,2 (`M` DF2) | 9/9, 58,0 (0,11 ремонта) |
| `needle` (~100–120K) | 2/2 | 2/2 | 2/2 (`M` 3×) | **2/2 @120 425** (1 559 префилл) |
| `refusal` (10 запросов, `MAX=8192`, stock) | **0/10** (все) | 1/10 (`low`), 0/10 (`high`) | **0/10** (`low`/`high`) | **0/10** (`low`/`high`) |
| HumanEval `low` (`max=16384`) | 154/164 (93,9 %) | **161/164 (98,2 %)** | 157/164 (95,7 %) / 153 (`S24`) | 156/164 (95,1 %) |
| HumanEval **лучший уровень** | 160/164 (`xhigh`, 97,6 %) | 161/164 (`low`, 98,2 %) | 158/164 (`high`, 96,3 %) | **162/164 (`off`, 98,8 %)** |
| Макс. подтверждённый контекст | **1M** (`974K–1 021K`) | 128K (`q8_0`, `-kvu`) | 128K (`kv-streaming`) | 128K (`needle` @120,4K) |

## Скорость и конкурентность

<p align="center">
  <img src="assets/dashboard/chart-4model-throughput.svg" alt="Сравнение скорости 4 моделей (честный wall tok/s)" width="100%" />
</p>

## Масштабирование уровня рассуждений

<p align="center">
  <img src="assets/dashboard/chart-effort-scaling.svg" alt="Масштабирование reasoning effort: HumanEval против расхода токенов" width="100%" />
</p>

## Что реально дало прирост (до → после)

<p align="center">
  <img src="assets/dashboard/chart-optimization-deltas.svg" alt="До и после ключевых оптимизаций на RTX 3090" width="100%" />
</p>

## Длинный контекст и агентный цикл

<p align="center">
  <img src="assets/dashboard/chart-depth-and-agents.svg" alt="Префилл 91K-104K и задержка агентного цикла на 9 задач" width="100%" />
</p>

## Негативные результаты и ловушки замеров

Подробный разбор: [`docs/negative-results.md`](docs/negative-results.md).
- Тихий откат на CPU в `llama-server b13413` без CUDA 13 на `LD_LIBRARY_PATH`.
- Буферизация `content` после `reasoning_content` в `maya-ds4` (раздувает `short_code` до ~312, `panel` до 619K, `needle` до 79K tok/s). Честные цифры — `batch[1]`, `club`, `realdepth`, `agg_wall_tps` и `enable_thinking=false` (**97,0 tok/s**).
- Без `-kvu` при `-np 8` `llama-server` режет 128K на 8×16K слотов и отдаёт HTTP 400 на 80K запросах.
- `int8` KV на Qwen4 падает на 1M (`qsa_indexer.cu:1409`) — для 1M нужен `seal2`.
- `ngram-mod` запоминает повторный промпт `short_code` (363,7 tok/s отброшены).
- Сторонний клейм `1 039 tok/s` на одной карте не воспроизвёлся на собственном харнессе `c1json`.
- Два 3×3090 прогона DS4, попавших на живой конфликт на GPU 0, полностью исключены.

## Соседние репозитории

- [`qwen4-35b-a3b-lab`](https://github.com/sayomiyori/qwen4-35b-a3b-lab) — 30 этапов Qwen4, скрипты BAR1 P2P DKMS, `1M seal2`, `QEngine --replicas 3`
- [`glimmer15-lab`](https://github.com/sayomiyori/glimmer15-lab) — полный свип Muse Glimmer 1.5 (`n_max=3..32`, `Q4_K_XL`, `Q8_0`)
- [`3x3090-moe-flash-lab`](https://github.com/sayomiyori/3x3090-moe-flash-lab) — GLM-5.3-Flash (`Maya-M` + `Maya-S24`) и DeepSeek-V4.1-Flash-1214 (`Maya-XS`)
- [`rtx3090-videogen-lab`](https://github.com/sayomiyori/rtx3090-videogen-lab) · [`3x3090-ai-lab`](https://github.com/sayomiyori/3x3090-ai-lab)

Лицензия MIT на скрипты, бенчи и графику; веса моделей и движки распространяются под своими лицензиями.
