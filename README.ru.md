<div align="center">

<img src="assets/hero-banner.svg" alt="rtx3090-llm-benchmarks — Qwen4, Glimmer 1.5, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1214 на 1x-3x RTX 3090" width="100%" />

<p>
  <a href="README.md"><img src="https://img.shields.io/badge/LANG-English-3A262B?style=flat-square&labelColor=140F11" alt="English" /></a>
  <img src="https://img.shields.io/badge/LANG-%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-DC2626?style=flat-square&labelColor=140F11" alt="Русский" />
  <a href="https://github.com/sayomiyori/rtx3090-llm-benchmarks/actions/workflows/verify.yml"><img src="https://img.shields.io/github/actions/workflow/status/sayomiyori/rtx3090-llm-benchmarks/verify.yml?branch=main&style=flat-square&label=CI&labelColor=140F11" alt="Статус CI" /></a>
  <a href="https://sayomiyori.github.io/rtx3090-llm-benchmarks/"><img src="https://img.shields.io/badge/LIVE-Interactive%20Dashboard-DC2626?style=flat-square&logo=githubpages&logoColor=F4EEEC&labelColor=140F11" alt="Интерактивный дашборд" /></a>
  <a href="https://github.com/sayomiyori/rtx3090-llm-benchmarks/stargazers"><img src="https://img.shields.io/github/stars/sayomiyori/rtx3090-llm-benchmarks?style=flat-square&logo=github&logoColor=F4EEEC&color=F59E0B&labelColor=140F11" alt="GitHub Stars" /></a>
  <a href="llms.txt"><img src="https://img.shields.io/badge/AI-llms.txt-3A262B?style=flat-square&labelColor=140F11" alt="llms.txt" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-3A262B?style=flat-square&labelColor=140F11" alt="MIT License" /></a>
</p>

<p>
  <a href="assets/dashboard/badge-solo-speed.svg"><img src="assets/dashboard/badge-solo-speed.svg" alt="915.9 tok/s peak solo на Qwen4 TP3 P2P (693.5 1x PR #713)" width="32%" /></a>
  <a href="assets/dashboard/badge-fleet-batch.svg"><img src="assets/dashboard/badge-fleet-batch.svg" alt="4,729 tok/s агрегат на 48 потоках (QEngine 2.4 stock)" width="32%" /></a>
  <a href="assets/dashboard/badge-humaneval.svg"><img src="assets/dashboard/badge-humaneval.svg" alt="98.8% HumanEval pass@1 (162/164) на DeepSeek-V4.1-Flash-1214" width="32%" /></a>
</p>

<p>
  <a href="assets/dashboard/badge-giant-moe.svg"><img src="assets/dashboard/badge-giant-moe.svg" alt="748B DeepSeek-V4.1-Flash-1214 на 2x RTX 3090 (97-118 tok/s)" width="32%" /></a>
  <a href="assets/dashboard/badge-context-1m.svg"><img src="assets/dashboard/badge-context-1m.svg" alt="1M контекст на Qwen4 seal2 KV (префилл 10,407 tok/s @104K)" width="32%" /></a>
  <a href="assets/dashboard/badge-speculative.svg"><img src="assets/dashboard/badge-speculative.svg" alt="Ускорение 7.3x на Glimmer 1.5 glimmer-turbo (55.5 -> 404.9 tok/s)" width="32%" /></a>
</p>

</div>

---

**Опорный хаб бенчмарков локальных LLM на RTX 3090 — посмотри сюда до того, как крутить первый флаг.** Пять открытых моделей — **Qwen4-35B-A3B**, **Muse Glimmer 1.5 30B**, **GLM-5.3-Flash (321B-A18B)**, **DeepSeek-V4.1-Flash-1214 (748B)** и **Hy4.1-Flash (220B-A12B + 63.5B Engram)** — замерены в лоб на **1×, 2× и 3× NVIDIA RTX 3090 (24 GiB, `sm_86`, 3×32 GiB BAR1 P2P 52,1 GB/s bi / 26,4 GB/s uni, без NVLink)** + **AMD EPYC 7543** + **503 GiB RAM** более чем на 12 движках (`seppia d1d7b4f–v0.8.8/PR #713`, `QEngine 2.2.0–2.5.0`, `qwen4_fast v0.4.1`, `Project Maya v1.2.32–1.2.40`, `Basalt-Ampere v0.11.0-ampere.2`, `NInfer-all`, `glimmer-turbo`, `chonk.cpp v1.2.2`, `llama.cpp b13413–b13683`, `llamAmpere v0.9.0.5–v0.9.3`, `Strata`, `RustingStrata v1.8.9`, `vLLM 0.34.0`).

- **Интерактивный сайт с фильтрами:** [sayomiyori.github.io/rtx3090-llm-benchmarks](https://sayomiyori.github.io/rtx3090-llm-benchmarks/)
- **Машиночитаемые данные:** [`benchmarks/results.json`](benchmarks/results.json) · **Индекс для AI-агентов:** [`llms.txt`](llms.txt)
- **Честные правила:** рядом с каждой цифрой указаны число GPU, движок, веса, драфтер, уровень рассуждений, глубина контекста и способ подсчёта. Сток и обратимый разгон памяти `+1000 MHz` разделены. Все негативные результаты и отброшенные прогоны опубликованы открыто.
- **Свежее по Hy4.1-Flash (`25–26.12.2026`, 6 движков на 3× RTX 3090):** **`Basalt-Ampere v0.11.0-ampere.2` (`INT4-Q4_K`, `--ple-io ram`)** показал `65,3` соло (`66,9` в свипе), **`173,8` FULL / `180,3` свип `@8`**, `1 924 / 61,0` @81,8K, `67,2` B-tree (`True`), **`9/9` agent serial (`431,4 с`) и `p4` (`269,0 с`, `89,8 tok/s`)**, **`154/164 (93,9 %)` HE `off` (`237,4 с`)**. **`Maya v1.2.40 Maya-S` (`IQ2_S` + `DFly2.1`, 100% VRAM)** дал **`112,5 tok/s` соло** и **`96,3` @81,8K** (`153/164` HE за `176,0 с`, `6/9` agent). Сырые логи: [`results/hy41-dec26/`](results/hy41-dec26/) · Полный свип: [`3x3090-moe-flash-lab`](https://github.com/sayomiyori/3x3090-moe-flash-lab).
- **Свежее по Qwen4 (`25–30.12.2026`, `seppia v0.8.5`–`v0.8.7`, `main v0.8.8` и `PR #713`):** на 1× RTX 3090 `seppia v0.8.5` вышел на **`1 330,4 tok/s @8`** (`int8` 262K) и **`155/164 (94,5 %)` HumanEval `off` за `41,1 с`**, `v0.8.6-pre` починил `#605` (`7 665` @104K) и дал `1 255,2 @4` (`seal2`), а 30 декабря **`PR #713`** (`2329333d` на `320 W` GPU 0) поставил новые однокарточные рекорды: **`693,5 tok/s`** (`seal2 512K`), **`689,3 tok/s`** (`seal2 1M`), **`298,9` `T=0.6` / `325,8` `T=0`** проза, `1 270,7 @4` (`int8`) и **`509,8 tok/s`** на 4-поточном XGrammar JSON-schema с `--max-batch 4` (+57,7 % к `v0.8.2`). В официальном `v0.8.7` (`155/164` HE, `6 434` @214K `1M`) просел декод `>2K` (`btree 361`) и авто-слоты `seal2` (`slots=2`), что закрывается `#713` и `--max-batch 4`. Полный 36-этапный лог: [`qwen4-35b-a3b-lab`](https://github.com/sayomiyori/qwen4-35b-a3b-lab).
- **Свежее по DS4.1 на 3× RTX 3090 TP3 (`22–24.12.2026`):** постоянный **BAR1 3× 32 GiB** и фикс ACS `0000:c0:03.1` дали **`51,96–52,14 GB/s` bi / `1,03–1,06 мкс`** P2P. **DeepSeek-V4.1-Flash-1214** на `Maya v1.2.35–1.2.39` TP3 показал **`157,9` соло (`175,6` пик)**, **`154,5 @8` с DSpark / `182,2 @8` без DSpark**, **`3 452 / 81,6` @102K**, **`161/164` HE `off` за `291,9 с`** и **`32,0 с` @83,6K**; **`NInfer-all 2026-12-24.5`** — **`172,0 @8`** и **`162/164` HE `low`**; исправленный **`llama.cpp b13683`** — `58,1 tok/s`. Подробности: [`docs/ds41-maya1235-rebar-p2p-dec22.md`](docs/ds41-maya1235-rebar-p2p-dec22.md), [`docs/ds41-overnight-dec22.md`](docs/ds41-overnight-dec22.md), [`docs/ds41-llama-fit-dec24.md`](docs/ds41-llama-fit-dec24.md).

---

## Какую модель и движок ставить?

| Задача | Железо | Победитель | Ключевые цифры | Конфиг |
| :--- | :---: | :--- | :--- | :--- |
| **Самый быстрый кодинг и агенты** | 1× 3090 | **Qwen4-35B-A3B** | **693,5 tok/s** (`seppia PR #713` `320 W`) · **691,2** (`d1d7b4f`) · **1 330,4 @8** и **800,4 HE wall (41,1 с)** (`v0.8.5`) · **10 407 префилл** (`v0.8.2`) | `seppia` (`v0.8.2`–`PR #713`) / `qwen4_fast v0.4.1` / `QEngine 2.5.0` |
| **Максимум HumanEval** | 2× / 3× 3090 | **DeepSeek-V4.1-Flash-1214** | **162/164 (98,8 %)** (`Maya 2× off` 424 с и `NInfer 3× low`), **157,9 соло / 182,2 @8** (`Maya TP3`) | `maya-ds4` `tp3` (`DS4_AR_P2P=1`) или `tp2u`, `NInfer-all` |
| **Лучшее качество + формат на 1 карте** | 1× 3090 | **Muse Glimmer 1.5 30B** | **161/164 (98,2 %)** HE `low`, **7/7** `panel`, **404,9 tok/s** (`426,9` warm, **92,1** @91K) | **`glimmer-turbo`** `IQ4_XS` + `dflash-BF16` tree (`207 @1 / 375,4 @8`) |
| **Контекст 1M на одной карте** | 1× 3090 | **Qwen4-35B-A3B** | **974K–1 021K**, **136–166 tok/s**, 2/2 иголки, **префилл 9 622** (`v0.8.2`) | `seppia` + **`seal2` KV** (`int8` падает на 1M) |
| **321B MoE на двух картах** | 2× 3090 | **GLM-5.3-Flash `Maya-S24`** | **69,3 tok/s** (+41 % к `Maya-M` 2×), **153/164** HE, префилл 2 088 | `maya` v1.2.32 MTP `--prefill 32768` |
| **748B MoE высокий батч** | 2× / 3× 3090 | **DeepSeek-V4.1-Flash-1214** | **182,2 @8** (`Maya TP3` без DSpark) · **172,0 @8** (`NInfer TP3`) · **117,8 @8** (2× `tp1`) | `maya-ds4` TP3 (`DS4_TP_UNEVEN_HEADS=1`) / `NInfer-all` |
| **220B MoE INT4 агенты и батч** | 3× 3090 | **Hy4.1-Flash (`Basalt-Ampere` / `Maya-S`)** | **173,8–180,3 @8**, **9/9** agent (`p4 89,8`), **154/164** HE (`Basalt`) · **112,5 соло / 96,3 @82K** (`Maya-S`) | `Basalt-Ampere v0.11.0-ampere.2` (`INT4-Q4_K`) / `Maya-S` (`IQ2_S`) |
| **Максимум TP3 и мультиагентного флота** | 3× 3090 | **Qwen4-35B-A3B** | **915,9** TP3 P2P (`953,2` пик) · **4 729,0 tok/s @48 сток** | `QEngine 2.4.0` `--replicas 0` (TP3) или `--replicas 3` (`B`) |

---

## Граница Парето

<p align="center">
  <img src="assets/dashboard/chart-4model-frontier.svg" alt="Граница Парето: HumanEval pass@1 против честной скорости декода" width="100%" />
</p>

## Сводная таблица по 5 моделям

| Метрика (`low`, 128K, если не указано иначе) | Qwen4-35B-A3B (1× `seppia` + DF2) | Glimmer 1.5 30B (1× `llama.cpp` + df2) | GLM-5.3-Flash (`Maya-M` 3× / `S24` 2×) | DeepSeek-V4.1-Flash-1214 (2× `tp2u` / 3× `tp3`) | Hy4.1-Flash (`Basalt` INT4 / `Maya-S` IQ2_S 3×) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Архитектура | ~3B / 35B MoE | 30B dense | ~18B / 321B MoE | 748B MoE (`Maya-XS`) | 12B / 220B MoE (+63.5B Engram) |
| `short_code` (честный wall) | **575,8** (`667,1` `off`) | 363,1 (`404,9` turbo) | 64,6 (`M`) / 67,0 (`S24` 2×) | 97,0 (`2× off`) / **157,9** (`3× TP3 off`) | 65,3 (`Basalt off`) / **112,5** (`Maya-S off`) |
| `batch` 1 / 4 / 8 (агрегат tok/s) | **469,2 / 487,2 / 487,8** | 157,3 / 286,8 / 323,2 | 56,8 / 89,5 / 95,5 (`M` 3×) | 102,0 / 143,3 / 154,5 (`TP3`) · **182,2 @8** (`DSpark off`) | 63,6 / 127,4 / **173,8** (`180,3` свип, `Basalt`) |
| `realdepth` префилл / декод (~82–104K) | **6 851 / 411,7** | 1 267 / 70,3 | 2 378 / 64,5 (`M` 3×) | **3 452 / 81,6** (`3× TP3`; `2×`: 1 649 / 63,5) | 1 924 / 61,0 (`Basalt`) · 1 457 / **96,3** (`Maya-S`, @81,8K) |
| `club` T=0,6 эссе / код | **252,0 / 405,2** | 71,1 / 132,3 | 63,3 / 74,8 (`M` DF2) | 88,9 / 121,9 (`TP3`; `2×`: 69,0 / 87,9) | 62,2 / 63,8 (`Basalt`) · **110,8 / 110,5** (`Maya-S`) |
| `club` T=0 эссе / код | **314,2 / 474,1** | 67,2 / 126,0 | 63,9 / 75,5 (`M` DF2) | 93,7 / **132,8** (`TP3`; `2×`: 69,1 / 92,3) | 62,5 / 64,1 (`Basalt`) · **110,5 / 110,5** (`Maya-S`) |
| `long_gen` (1 500 ток., русский) | **236,9** | 57,7 | 60,3 (`M` MTP) | 81,3 (`TP3`) / 58,2 (`2×`) | — |
| `panel` (7 проверок формата) | 5/7 | **7/7** | 3/7 (утечка `<\|user\|>`) | **7/7** (`TP3`) / 6/7 (`2×`) | 6/7 (`Basalt`/`Maya-S`) · **7/7** (`Maya-M`) |
| `agent_loop` serial (9 задач) | **9/9, 3,4 с/задача** | 9/9, 7,8 с/задача | 9/9, 15,5 с/задача (`M` DF2) | 9/9, 23,4 с (`TP3`) / 47,7 с (`2×`) | **9/9, 47,9 с/задача** (`Basalt`) · 6/9 (`Maya-S`) |
| `agent_loop` p4 (pass, tok/s) | **9/9, 331,2** | 9/9, 126,8 | 9/9, 38,2 (`M` DF2) | 9/9, 79,0 (`TP3`) / 58,0 (`2×`) | **9/9, 89,8** (`Basalt`, `269,0 с`) |
| `needle` (~100–120K) | 2/2 | 2/2 | 2/2 (`M` 3×) | **2/2 @120 425** (1 559 префилл) | — |
| `refusal` (10 запросов, `MAX=8192`, stock) | **0/10** (все) | 1/10 (`low`), 0/10 (`high`) | **0/10** (`low`/`high`) | **0/10** (`low`/`high`) | **0/8** (`Basalt`, timeout #9) · 3/10 пустые (`Maya-S`) |
| HumanEval `low` / `off` (`max=16384`) | 154 (`low`) / 153 (`off`) | **161/164 (98,2 %)** | 157/164 (95,7 %) / 153 (`S24`) | 156–159 (`low`) / **161–162 (`off`)** | **154/164 (93,9 %, `Basalt off`)** / 153 (`Maya-S off`) |
| HumanEval **лучший уровень** | 160/164 (`xhigh`, 97,6 %) | 161/164 (`low`, 98,2 %) | 158/164 (`high`, 96,3 %) | **162/164 (`2× off` и `NInfer 3× low`, 98,8 %)** | 154/164 (`Basalt off`, 93,9 %) |
| Макс. подтверждённый контекст | **1M** (`974K–1 021K`) | 128K (`q8_0`, `-kvu`) | 128K (`kv-streaming`) | 128K (`needle` @120,4K) | 128K (`realdepth` @81,8K) |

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

## Обновление движков (20–21 декабря): было → стало

Все прогоны шли на **GPU 1 (сток 0 MHz)**, кроме `QEngine v2.5.0 TP2` на GPU `[1,2]`. Сырые санитизированные логи: [`results/engine-refresh-dec20/`](results/engine-refresh-dec20/).

| Движок | Было → Стало | Модель | Ключевые изменения | Вердикт |
| :--- | :--- | :--- | :--- | :--- |
| **`seppia`** | `d1d7b4f` / `v0.7.0` → **`v0.8.2`** (`cu134`) | Qwen4 `UD-IQ4_XS` + DF2 | Solo `int8`: `691,2 → 475,1` (`474,5` `--max-batch 1`); **холодный префилл 104K: `7 688 → 10 407` (+35 %)** / `seal2` **`9 622` (+36 %)**; **`seal2 512K @8`: `791,9 tok/s` (0 ошибок, починен краш `@4`!)**; `agent_serial` `9/9, 5,4 с`; `HE low` `151/164` | Мощный префилл и починка батча; регресс solo-декода |
| **`QEngine`** | `2.2.0` / `2.4.0` → **`2.5.0`** (`2cfbac7`) | Qwen4 `B` и `A-KF` | `1× B`: `522,7 → 674,3 →` **`680,7` (`697,1` warm)**, `1 198,2 @8`, `1 655,5 @32`, 104K cold **`8 337 / 259,6`**; `1× A-KF`: `571,1 → 576,9` (`586,6` warm), 104K cold **`9 315 / 270,6`** (*171K `17 055–17 199` попал в prefix cache*). Из Stage 32 (`2.4.0`): **`915,9` TP3 B** и **`4 729,0 @48` сток** | **Новый лучший 1× QEngine**; `TP2 [1,2]` поймал ошибку P2P → откат на host-staged (`676,9` / `2 065,5 @32`) |
| **`llamAmpere`** | `v0.9.0.5` → **`v0.9.1.2`** (`cuda12`) | Qwen4 и Glimmer 1.5 | Qwen4: `369,0 → 375,5` (`384,4` warm), B-tree `351,5 → 360,8`, 104K `3 319 / 208,2`. Glimmer: `311,1` solo, **`367,0 @8` (+13,6 % к `b13413`)**, **префилл 91K `1 343` (+6 %)** | Небольшой плюс на Qwen4; отличный батч и префилл на Glimmer |
| **`llama.cpp`** | `b13413` (`cu132`) → **`b13559`** (`cu135`) | Glimmer 1.5 `IQ4_XS` + df2 | **`short_code`: `363,1 → 381,5 tok/s`** (**6,9×** к 55,5), B-tree `266,1` (`True`), **`batch 1/4/8`: `159,9 / 338,5 / 372,0` (+15,1 % @8)**, 91K `1 268 / 66,3` | Сильный апстрим-рост (побит `glimmer-turbo`) |

## Новые движки декабря 2026 (найдено через `/last30days`)

Сырые логи: [`results/new-engines-dec21/`](results/new-engines-dec21/). Оба прогона — **1× RTX 3090 (GPU 1, сток 0 MHz)** на уже скачанных `UD-IQ4_XS` весах.

| Движок | Модель | `short_code` | `btree` | `club` T=.6 / T=0 | `batch 1/4/8` | `realdepth` (~91–104K) | `agent_serial` / HE | Вердикт |
| :--- | :--- | ---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **[`qwen4_fast v0.4.1`](https://github.com/chenwainuo/qwen4_fast)** | Qwen4 `UD-IQ4_XS` (`.q4iq`, `262K int8`, `hybrid`) | `633,5 off` / `455,6 low` | `466,8` (`True`, 10 кл.) | **`308,3/505,2`** · **`299,5/510,7`** | **`564,9`** / `563,8` / `564,2` (1 слот) | `5 096 / 280,8` | `9/9, 6,0 с` · **`155/164 off` (`666,5` wall!)** | **Новый чемпион Qwen4 HE `off` и `club`** (+15,5 % HE wall, +19–25 % `club`) |
| **[`glimmer-turbo`](https://github.com/NevermindNilas/glimmer-turbo)** | Glimmer 1.5 `IQ4_XS` + `dflash-BF16` (`tree` `-np 1` / `df2` `-np 8`) | **`404,9`** (`426,9` warm) / `396,5` | **`301,9`** (`True`, 10 кл.) | **`90,8/171,2`** · **`97,7/154,1`** | **`207,0 / 365,7 / 375,4`** | `1 233` / **`92,1`** (+39 %!) | **`9/9, 6,8 с`** (-13 %) | **Новый чемпион Glimmer 1.5 по всем 1× метрикам** (**7,3×** к 55,5) |

## Расширенная линейка моделей на 1× RTX 3090 (Dec 21, `/last30days` + новые движки)

Подробные таблицы, свипы, сравнения «было → стало» и команды запуска: [`docs/new-models-dec21.md`](docs/new-models-dec21.md) · Сырые логи: [`results/new-models-dec21/`](results/new-models-dec21/).

| Модель | Лучший движок и конфиг (1× RTX 3090 сток) | `short_code` (честный) | `batch 1/4/8` | `realdepth` | `panel` / `refusal` | `agent_serial` | HumanEval (`max=16384`) |
| :--- | :--- | ---: | :--- | :--- | :--- | :--- | :--- |
| **Gemma 4 26B-A4B-it** (26B MoE) | `b13559` `UD-Q4_K_XL` + `MTP n_max=8`, `128K q8_0` | **284,9 EN / 298,0 RU** | **282,5 / 643,1 / 791,2** | 2 628 / 52,4 (`@108K`) | 4/7 · **0/10** | **9/9, 7,6с** (0,44 рем.) | **162/164 (98,8 %)** `off`, **582,9 wall (`82,8с`!)** |
| **Inkling 2 Mini** (26.4B loop MoE) | **`maya-ik2`** + pinned `dspark` (`302 tok/s`) / `b13559` (`q8_0` HE) | **302,0 EN / 210,7 RU** (`maya`) | 111,4 / 178,6 / 179,9 (`p4`) | **2 140 / 115,8** (`@108K`) | 6/7 · **0/10** | 8/9, **9,1с** (`maya`) · **9/9, 15,5с** (`b13559`) | **162/164 (98,8 %)** `low` (`517,9с`, `b13559`) · `159/164` (`maya`) |
| **Qwen3.8-27B** (dense 27B) | `b13559` `UD-Q5_K_M` + встр. `draft-mtp`, `64K q8_0` | 103,0 (91,1 % MTP) | 82,7 / 227,5 / 299,3 | 1 109 / 72,7 (`@52K`) | 5/7 · **0/10** | 9/9, 18,5с (0,22 рем.) | **160/164 (97,6 %)** `off`, 289,0 wall (`358,2с`) |
| **NemoChonk-Nano-95B** (95.2B MoE) | **`chonk.cpp v1.2.2`** `Q8_0-MXFP4` + `MTP-2`, `-ub 512` `32K` | **99,4 EN / 107,6 RU** (`16K`) | 77,5 / **125,5 / 134,9** (`-np 4`) | 1 607/81,2 (`-ub 4096`) · 455/78,4 (`-ub 512`) | **7/7** · **0/10** | 9/9, 19,5с (0,22 рем.) | 156/164 (95,1 %) `low`, 93,2 wall (`1 579с`) |
| **Qwen3.8-Flash-Next** (125B `qwen4exp`) | **`Strata qwen4exp`** + **`DFlash2` `c=0.80`**, `128K int8` | **168,2 EN / 178,6 RU** (**2,30×**) | 86,5 / 92,8 / 93,9 (`nodraft`) | **3 652 / 109,1** (**10,4×**) | 6/7 · **0/10** | **9/9, 7,2с** (**4,78×**) | **157/164 (95,7 %)** `off`, **`269,7с` (5,31×)** (`159/164` `b13559`) |

**Главные прорывы:** **`Gemma 4 26B-A4B-it`** (`MTP n_max=8`, `19,9 GiB`) ставит новый рекорд на 1× RTX 3090: **`162/164 (98,8 %)` HumanEval за `82,8 с`** (**в `6,25×` быстрее** Inkling 2 Mini на `b13559`) и **`791,2 tok/s` на батче `@8`**. **`maya-ik2`** с pinned 384M `dspark` разгоняет `Inkling 2 Mini` до **`302,0 tok/s` EN / `452,7` B-tree**, а **`Strata feat/looped-qwen4exp + DFlash2`** разгоняет 88 ГБ `Qwen3.8-Flash-Next` до **`178,6 tok/s` RU и `3 652 tok/s` префилла на 104K (`10,4×` к `b13559`)**.

## Негативные результаты и ловушки замеров

Подробный разбор: [`docs/negative-results.md`](docs/negative-results.md).
- Тихий откат на CPU в `llama-server b13413` и `b13559` (папка `cudart` лежит рядом) без CUDA 13 на `LD_LIBRARY_PATH`.
- На `seppia v0.8.2` solo-декод просел с `691,2` до `475,1` (`--max-batch 1` дал те же `474,5`), зато префилл 104K вырос на +35–36 % и починился `seal2 512K @8`.
- `QEngine v2.5.0 TP2` на GPU `[1,2]` поймал `[comm] P2P data check FAILED` (27/27 битых трансферов), откатился на `pinned host memory` и завис в `realdepth` 80K (`pp_prefill`). Причина не изолирована от пары `GPU 1↔2` (в Stage 32 `2.4.0` на `[0,1,2]` P2P проходил).
- `QEngine 2.5.0` `realdepth128k` (171K) попал в prefix cache на первых 104K (`17 055–17 199` warm против честных `8 337–9 315` cold).
- Буферизация `content` после `reasoning_content` в `maya-ds4` (раздувает `short_code` до ~312, `panel` до 619K, `needle` до 79K tok/s). Честные цифры — `batch[1]`, `club`, `realdepth`, `agg_wall_tps` и `enable_thinking=false` (**97,0 tok/s**).
- Без `-kvu` при `-np 8` `llama-server` режет 128K на 8×16K слотов и отдаёт HTTP 400 на 80K запросах.
- `int8` KV на Qwen4 падает на 1M (`qsa_indexer.cu:1409`) — для 1M нужен `seal2`.
- `ngram-mod` запоминает повторный промпт `short_code` (363,7 tok/s отброшены).
- Сторонний клейм `1 039 tok/s` на одной карте не воспроизвёлся на собственном харнессе `c1json`.
- Два 3×3090 прогона DS4, попавших на живой конфликт на GPU 0, полностью исключены.

## Соседние репозитории

- [`qwen4-35b-a3b-lab`](https://github.com/sayomiyori/qwen4-35b-a3b-lab) — 36 этапов Qwen4 (8 движков, `seppia v0.8.5`–`PR #713`), скрипты BAR1 P2P DKMS, `1M seal2`, `QEngine --replicas 3`
- [`glimmer15-lab`](https://github.com/sayomiyori/glimmer15-lab) — полный свип Muse Glimmer 1.5 (`n_max=3..32`, `Q4_K_XL`, `Q8_0`)
- [`3x3090-moe-flash-lab`](https://github.com/sayomiyori/3x3090-moe-flash-lab) — GLM-5.3-Flash (`Maya-M` + `Maya-S24`), DeepSeek-V4.1-Flash-1214 (`Maya-XS` TP2/TP3 + `NInfer-all`) и **Hy4.1-Flash** (`Basalt-Ampere` + `Maya-S`/`Maya-M` + `llama.cpp`)
- [`rtx3090-videogen-lab`](https://github.com/sayomiyori/rtx3090-videogen-lab) · [`3x3090-ai-lab`](https://github.com/sayomiyori/3x3090-ai-lab)

Лицензия MIT на скрипты, бенчи и графику; веса моделей и движки распространяются под своими лицензиями.
