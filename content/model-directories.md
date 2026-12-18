# Free Model Directories and GGUF Collections

Finding genuinely free, high-quality local AI models can be frustrating. Many "free" lists include models that require paid licenses for commercial use, or they link to services that charge for access. This guide catalogs the best truly free model directories and GGUF collections—every resource here is free to download, free to run locally, and free to use commercially unless explicitly noted.

## What Is GGUF?

GGUF (GPT-Generated Unified Format) is the standard file format for quantized local LLM models. Quantization compresses a model's weights from 16-bit or 32-bit floating point numbers down to 4-bit, 8-bit, or even lower precision. This drastically reduces file size and memory requirements with minimal quality loss.

For example, a 7B parameter model at 16-bit precision takes ~14 GB. The same model quantized to 4-bit (Q4_K_M) takes ~4 GB and runs on 8 GB RAM.

GGUF files are single-file, self-contained, and work with:
- **llama.cpp** (the original C++ inference engine)
- **Ollama** (imports GGUF via Modelfiles)
- **LM Studio** (drag-and-drop GGUF loading)
- **KoboldCPP** (web UI for local models)
- **Text Generation WebUI** (popular Gradio interface)

Every directory below provides direct GGUF downloads with no account required.

## Hugging Face: The Primary Source

Hugging Face (huggingface.co) hosts the vast majority of free, open-license LLMs. The key is knowing how to filter for genuinely free models.

### How to Search on Hugging Face

1. Go to https://huggingface.co/models
2. Click "Libraries" → select "GGUF"
3. Click "License" → select "apache-2.0", "mit", "bsd-3-clause", "cc-by-4.0", or "other" (then check each model's license manually)
4. Sort by "Downloads" or "Likes" to find popular, well-tested models

### Top Free Model Publishers on Hugging Face

**TheBloke** (https://huggingface.co/TheBloke) — Historically the largest GGUF publisher. Provides quantized versions (Q2_K through Q8_0) of almost every major open model. All free, Apache 2.0 or MIT licensed. Note: TheBloke has reduced activity recently; check for newer models elsewhere.

**QuantFactory** (https://huggingface.co/QuantFactory) — Active publisher with high-quality GGUF quantizations of newer models like Qwen2.5, Llama 3.2, Nemotron 3 Ultra. Uses modern quantization methods (IQ, K-quants). Free licenses.

**bartowski** (https://huggingface.co/bartowski) — Excellent GGUF quantizations with detailed benchmarking notes. Focuses on recent releases. Free licenses.

**unsloth** (https://huggingface.co/unsloth) — Optimized GGUF and other formats from the Unsloth fine-tuning team. Often faster inference. Free licenses.

**NVIDIA** (https://huggingface.co/nvidia) — Official Nemotron, Nemotron 3 Ultra, and other NVIDIA models. Free for commercial use under NVIDIA's license (check each model card).

**MistralAI** (https://huggingface.co/MistralAI) — Official Mistral models (Mistral 7B, Mixtral 8x7B, Mistral Nemo). Apache 2.0 license.

**Qwen** (https://huggingface.co/Qwen) — Alibaba's Qwen models (Qwen2.5, Qwen2, Qwen1.5). Apache 2.0 license.

**Google** (https://huggingface.co/google) — Gemma, Gemma 2, PaliGemma models. Gemma license (free for commercial use with attribution).

**Microsoft** (https://huggingface.co/microsoft) — Phi-3, Phi-3.5, Orca models. MIT license.

**AllenAI** (https://huggingface.co/allenai) — OLMo, OLMoE, Tulu models. Apache 2.0 or similar permissive licenses.

### Direct GGUF Search Links

Pre-filtered searches you can bookmark:

- All GGUF models, sorted by downloads: https://huggingface.co/models?library=gguf&sort=downloads
- Apache 2.0 licensed GGUF: https://huggingface.co/models?library=gguf&license=apache-2.0&sort=downloads
- MIT licensed GGUF: https://huggingface.co/models?library=gguf&license=mit&sort=downloads
- Under 4 GB (for 8 GB RAM): https://huggingface.co/models?library=gguf&sort=downloads&search=0.5b+OR+1b+OR+1.5b+OR+2b+OR+3b
- Under 8 GB (for 16 GB RAM): https://huggingface.co/models?library=gguf&sort=downloads&search=7b+OR+8b

## GGUF-Specific Directories

These sites curate GGUF models specifically, often with comparison tables and hardware recommendations.

### GGUF.my.id (https://gguf.my.id)

A clean, searchable directory of GGUF models with size, quantization, and license info. Filters by model family, size, quantization method, and license. No ads, no tracking, completely free.

Features:
- Direct download links to Hugging Face
- Quantization comparison (Q4_K_M vs Q5_K_M vs IQ4_XS, etc.)
- VRAM/RAM requirements per quantization
- License badges on each model card

### LM Studio Model Directory (https://lmstudio.ai/models)

LM Studio's built-in model browser is also accessible via web. Shows GGUF models with one-click download into LM Studio. Filters by "runs on my hardware" based on your detected RAM.

### KoboldCPP Model List (https://github.com/LostRuins/koboldcpp/blob/master/model_list.json)

A JSON file listing hundreds of tested GGUF models with recommended settings for KoboldCPP. Includes context size, rope scaling, and prompt template info. Update periodically.

### Awesome-Local-LLMs (https://github.com/ggml-org/awesome-gguf)

The official GGML organization's curated list of GGUF resources. Includes model collections, quantization guides, and tooling. High signal, low noise.

## Specialized Model Collections

### Small Models for Low-End Hardware (< 4 GB)

Models that run on 8 GB RAM machines with headroom for the OS.

| Model | Size (Q4_K_M) | License | Best For |
|-------|---------------|---------|----------|
| Qwen2.5-0.5B | ~0.4 GB | Apache 2.0 | Ultra-fast, basic chat, coding help |
| Qwen2.5-1.5B | ~0.9 GB | Apache 2.0 | Strong reasoning for size, multilingual |
| SmolLM2-1.7B | ~1.0 GB | Apache 2.0 | Excellent benchmark scores, very fast |
| Gemma 2-2B | ~1.6 GB | Gemma | Strong general knowledge, safety tuned |
| Phi-3.5-mini | ~2.3 GB | MIT | Microsoft's best small model, long context |
| Llama 3.2-3B | ~2.0 GB | Llama 3.2 Community | Meta's latest small model, tool calling |

### Medium Models for 16 GB RAM (4-8 GB quantized)

| Model | Size (Q4_K_M) | License | Best For |
|-------|---------------|---------|----------|
| Qwen2.5-7B | ~4.2 GB | Apache 2.0 | Best all-rounder under 7B, coding, reasoning |
| Llama 3.1-8B | ~4.7 GB | Llama 3.1 Community | Meta's flagship open model, very capable |
| Mistral Nemo 12B | ~7.1 GB | Apache 2.0 | 128k context, strong multilingual |
| Nemotron 3 Ultra 8B | ~4.7 GB | NVIDIA | High benchmark scores, commercial-friendly |
| Phi-3.5-medium | ~8.5 GB | MIT | Strong reasoning, but larger |

### Large Models for 24-32 GB RAM (8-16 GB quantized)

| Model | Size (Q4_K_M) | License | Best For |
|-------|---------------|---------|----------|
| Qwen2.5-14B | ~8.5 GB | Apache 2.0 | Near-frontier quality, excellent coding |
| Llama 3.1-70B (Q4) | ~39 GB | Llama 3.1 Community | Too big for most local; use Q3 or offload |
| Nemotron 4 340B (Q4) | ~190 GB | NVIDIA | Not practical locally; listed for completeness |

### Specialized Models

**Code-focused:**
- CodeQwen1.5-7B (Apache 2.0) — Strong code generation
- DeepSeek-Coder-V2 (various sizes, check license) — Top-tier coding
- StarCoder2 (3B/7B/15B, BigCode license) — Code completion

**Multilingual:**
- Qwen2.5 (all sizes) — 29+ languages
- Mistral Nemo — 100+ languages
- Aya 23 (8B/35B, CC-BY-4.0) — 23 languages, Cohere

**Reasoning/Chain-of-Thought:**
- QwQ-32B (Apache 2.0) — Qwen with reasoning traces
- Nemotron 3 Ultra — Strong reasoning benchmarks
- OLMoE (Mixture of Experts) — Efficient large model

## How to Download GGUF Files Directly

### Using huggingface-cli (Python)

```bash
pip install huggingface_hub
huggingface-cli download Qwen/Qwen2.5-7B-Instruct-GGUF qwen2.5-7b-instruct-q4_k_m.gguf --local-dir ./models
```

### Using wget/curl (Direct Links)

On any model page, click the file you want, then "Copy download link." Use with wget:

```bash
wget -O qwen2.5-7b-q4_k_m.gguf "https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF/resolve/main/qwen2.5-7b-instruct-q4_k_m.gguf"
```

### Using aria2c (Faster, Resumable)

```bash
aria2c -x 16 -s 16 -o qwen2.5-7b-q4_k_m.gguf "https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF/resolve/main/qwen2.5-7b-instruct-q4_k_m.gguf"
```

## Importing GGUF into Ollama

Ollama can run any GGUF file via a Modelfile.

1. Download the GGUF file to a known location (e.g., `~/models/qwen2.5-7b-q4_k_m.gguf`)
2. Create a Modelfile:

```modelfile
FROM ./models/qwen2.5-7b-q4_k_m.gguf
TEMPLATE "{{ .System }}{{ .Prompt }}"
PARAMETER stop "<|im_end|>"
```

3. Create and run:

```bash
ollama create qwen2.5-7b-local -f Modelfile
ollama run qwen2.5-7b-local
```

## License Quick Reference

| License | Commercial Use | Modification | Distribution | Attribution |
|---------|---------------|--------------|--------------|-------------|
| Apache 2.0 | Yes | Yes | Yes | Required |
| MIT | Yes | Yes | Yes | Required |
| BSD-3-Clause | Yes | Yes | Yes | Required |
| CC-BY-4.0 | Yes | Yes | Yes | Required |
| Llama 3.x Community | Yes* | Yes* | Yes* | Required |
| Gemma | Yes* | Yes* | Yes* | Required |
| NVIDIA (Nemotron) | Yes* | Yes* | Yes* | Required |

*Check each model card for specific restrictions (e.g., Llama 3.x prohibits use to improve other LLMs).

## Keeping Your Collection Updated

Model quality improves monthly. Bookmark these update sources:

- **TheBloke's Hugging Face** — Check "Files and versions" for new quantizations
- **QuantFactory** — Actively publishes new models weekly
- **r/LocalLLaMA** (Reddit) — Community discusses new releases daily
- **Hugging Face Trending** — Filter by GGUF library
- **GGUF.my.id "New" sort** — See recently added models

## Summary

Start with Hugging Face's GGUF-filtered search. Use publishers like QuantFactory, bartowski, and official org accounts (Qwen, MistralAI, Google, Microsoft) for the most reliable, up-to-date quantizations. For hardware-constrained setups, stick to models under 4 GB quantized (Qwen2.5-1.5B, Phi-3.5-mini, Gemma 2-2B). All resources listed here are free to download, free to run locally, and free for commercial use under their respective licenses.