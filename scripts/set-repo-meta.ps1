# Sets SEO About description, homepage URL, and 20 topics across the 3 benchmark repos via `gh api`.
$ErrorActionPreference = "Stop"

function Set-RepoSeo {
  param(
    [string]$Repo,
    [string]$Description,
    [string]$Homepage,
    [string[]]$Topics
  )
  Write-Host "=== $Repo ==="
  if ($Homepage) {
    gh api -X PATCH "repos/$Repo" -f description="$Description" -f homepage="$Homepage" | Out-Null
  } else {
    gh api -X PATCH "repos/$Repo" -f description="$Description" | Out-Null
  }
  $payload = @{ names = $Topics } | ConvertTo-Json -Compress
  $tmp = [System.IO.Path]::GetTempFileName()
  [System.IO.File]::WriteAllText($tmp, $payload, [System.Text.UTF8Encoding]::new($false))
  try {
    gh api -X PUT "repos/$Repo/topics" --input $tmp | Out-Null
  } finally {
    Remove-Item $tmp -Force -ErrorAction SilentlyContinue
  }
  $info = gh repo view $Repo --json description,homepageUrl,repositoryTopics | ConvertFrom-Json
  $tcount = ($info.repositoryTopics | Measure-Object).Count
  Write-Host "  desc ($($info.description.Length)): $($info.description)"
  Write-Host "  homepage: $($info.homepageUrl)"
  Write-Host "  topics ($tcount): $(($info.repositoryTopics | ForEach-Object { $_.name }) -join ', ')"
}

Set-RepoSeo `
  -Repo "sayomiyori/rtx3090-llm-benchmarks" `
  -Description "RTX 3090 (1x-3x, BAR1 P2P) LLM benchmarks: Qwen4-35B-A3B (916 TP3, 4,729 @48 stock, 10.4K prefill, 666 HE wall), Glimmer 1.5 (404.9/426.9 glimmer-turbo, 375 @8), GLM-5.3-Flash 321B & DeepSeek-V4.1-Flash-1214 748B (98.8% HE off)." `
  -Homepage "https://sayomiyori.github.io/rtx3090-llm-benchmarks/" `
  -Topics @(
    "rtx-3090", "rtx3090", "local-llm", "llm-benchmarks", "llm-inference",
    "inference-benchmark", "qwen4", "glimmer", "glm-5", "deepseek-v4",
    "mixture-of-experts", "moe", "speculative-decoding", "dflash2", "llama-cpp",
    "seppia", "qengine", "project-maya", "pcie-p2p", "long-context"
  )

Set-RepoSeo `
  -Repo "sayomiyori/glimmer15-lab" `
  -Description "Muse Glimmer 1.5 30B vs Qwen4-35B-A3B on RTX 3090: 404.9 tok/s (426.9 warm, 7.3x glimmer-turbo), 207 @1 / 375.4 @8, 92.1 dec @91K, 7/7 panel, 161/164 (98.2%) HE, 9/9 agent loop (6.8s) & raw logs." `
  -Homepage "https://github.com/sayomiyori/rtx3090-llm-benchmarks" `
  -Topics @(
    "muse-glimmer", "glimmer-1-5", "qwen4", "qwen4-35b-a3b", "rtx-3090",
    "rtx3090", "local-llm", "llm-benchmarks", "llm-inference", "llama-cpp",
    "seppia", "dflash2", "speculative-decoding", "humaneval", "quantization",
    "gguf", "benchmarks", "agent-loop", "long-context", "local-ai"
  )

Set-RepoSeo `
  -Repo "sayomiyori/3x3090-moe-flash-lab" `
  -Description "GLM-5.3-Flash (321B-A18B: Maya-M 95.5 @8 & Maya-S24 69.3 tok/s on 2x3090) and DeepSeek-V4.1-Flash-1214 (748B: 98.8% HE off, 97-118 tok/s on 2x3090) on Project Maya v1.2.32." `
  -Homepage "https://github.com/sayomiyori/rtx3090-llm-benchmarks" `
  -Topics @(
    "glm-5", "glm-5-3-flash", "deepseek-v4", "deepseek", "project-maya",
    "rtx-3090", "rtx3090", "local-llm", "llm-benchmarks", "llm-inference",
    "mixture-of-experts", "moe", "tensor-parallelism", "pcie-p2p", "dflash2",
    "dspark", "humaneval", "quantization", "benchmarks", "local-ai"
  )
