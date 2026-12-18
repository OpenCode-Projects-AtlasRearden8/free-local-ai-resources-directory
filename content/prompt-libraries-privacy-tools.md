# Free Prompt Libraries and Privacy-Focused Local AI Tools

Good prompts and privacy-respecting tools are essential for getting useful results from local AI. This guide catalogs free prompt libraries, privacy-first interfaces, and utilities that work entirely offline or with local-only models. No paid tiers, no trialware, no mandatory accounts.

## Part 1: Free Prompt Libraries

A prompt library is a curated collection of prompt templates you can reuse for common tasks—writing, coding, summarization, brainstorming, and more. These libraries are free to copy, modify, and use with any local model.

### Awesome LLM Prompts (https://github.com/f/awesome-chatgpt-prompts)

One of the oldest and most widely used prompt collections. Originally built for ChatGPT but works perfectly with local models. Categories include:

- **Act as** prompts (e.g., "Act as a Linux terminal," "Act as a travel guide")
- **Writing** (essays, emails, stories, resumes)
- **Coding** (debugging, code review, SQL generation)
- **Analysis** (data analysis, logical reasoning, math)

All prompts are in a single Markdown file you can read directly on GitHub or clone:

```bash
git clone https://github.com/f/awesome-chatgpt-prompts.git
```

### Prompt Engineering Guide (https://github.com/dair-ai/Prompt-Engineering-Guide)

Maintained by DAIR.AI, this is the most comprehensive free guide to prompt engineering. It covers:

- Zero-shot, few-shot, and chain-of-thought prompting
- Self-consistency and knowledge generation
- Retrieval-augmented generation (RAG) patterns
- Model-specific prompting tips

Contains ready-to-use prompt templates for every major technique. Clone it:

```bash
git clone https://github.com/dair-ai/Prompt-Engineering-Guide.git
```

### PromptLab (https://github.com/Anurag-hazra/PromptLab)

A self-hosted prompt management tool you can run locally. Store, version, and test prompts against your local models without sending data to any cloud service.

Features:
- Prompt versioning
- A/B testing prompts side by side
- Variable templating (e.g., `{{name}}`, `{{topic}}`)
- Export prompts as JSON or Markdown

Install with Docker:

```bash
docker run -d -p 3000:3000 --name promptlab anuraghazra/promptlab:latest
```

Or build from source:

```bash
git clone https://github.com/Anurag-hazra/PromptLab.git
cd PromptLab
npm install
npm run dev
```

### Promptify (https://github.com/promptify/promptify)

A Python library for prompt management and generation. Works entirely offline. Install:

```bash
pip install promptify
```

### Local Prompt Collections You Can Copy Today

Here are proven prompt templates for common tasks, ready to paste into any local chat interface:

**Email writing:**

```
Write a professional but warm email to [RECIPIENT] about [TOPIC]. Keep it under 150 words. Use a friendly tone. Include a clear call to action.
```

**Meeting notes summary:**

```
Summarize these meeting notes into: (1) key decisions made, (2) action items with owners, (3) next meeting date and agenda. Notes: [PASTE NOTES HERE]
```

**Code review:**

```
Review this code for bugs, security issues, and readability. Suggest specific improvements with line references. Code: [PASTE CODE HERE]
```

**Book chapter outline:**

```
Create a detailed chapter outline for a nonfiction book about [TOPIC] aimed at [AUDIENCE]. Include 8-12 chapters with 3-5 subtopics each.
```

**ADHD-friendly task breakdown:**

```
Break this task into the smallest possible steps: [TASK]. For each step, estimate time (5-30 minutes) and suggest the very first physical action to take.
```

**Nurse-shift handoff (education only, not medical advice):**

```
Create a structured shift handoff template for a medical-surgical unit. Include patient status, pending tasks, medication changes, and safety concerns. Keep language professional and concise.
```

### Creating Your Own Prompt Library

Create a `prompts/` folder in your projects. Store each prompt as a separate Markdown file:

```
prompts/
  email-writing.md
  code-review.md
  meeting-summary.md
  book-outline.md
```

Use a text editor with template support (VS Code, Vim, Neovim, Obsidian) to quickly insert variables like `{{topic}}` or `{{recipient}}`.

## Part 2: Privacy-Focused Local AI Interfaces

These tools run entirely on your computer. No cloud calls, no accounts, no data leaving your machine.

### LM Studio (https://lmstudio.ai)

A desktop app for macOS, Windows, and Linux that lets you discover, download, and run GGUF models through a beautiful chat interface.

**Privacy features:**
- Models download directly to your computer
- All inference runs locally
- No telemetry without explicit opt-in
- No account required
- Works completely offline after download

**Download:** https://lmstudio.ai/download

**Usage:** Drag and drop a GGUF file into LM Studio, or browse the built-in model library and click download. Start chatting immediately.

### Jan (https://jan.ai)

An open-source, local-first alternative to LM Studio. Runs models via llama.cpp or Ollama backend. Fully offline capable.

**Privacy features:**
- Fully open source (AGPLv3)
- All data stored locally in SQLite
- No cloud dependencies
- Can be air-gapped after installation

**Install:**

```bash
# macOS
brew install --cask jan

# Linux (AppImage)
wget https://github.com/janhq/jan/releases/latest/download/jan.AppImage
chmod +x jan.AppImage
./jan.AppImage
```

### Enchanted (https://enchantedapp.com)

A native macOS and iOS app for local AI. Connects to Ollama, LM Studio, or runs models directly via llama.cpp.

**Privacy features:**
- Native macOS (no Electron overhead)
- Local model storage
- iCloud sync is optional and encrypted
- Open source

**Download:** Mac App Store or direct from website

### Msty (https://msty.app)

A cross-platform desktop app that connects to local models (Ollama, LM Studio, llama.cpp) and optionally cloud models. The local-only mode is fully free.

**Privacy features:**
- Local-first architecture
- No account required for local models
- Conversations stored locally
- Can disable all network access

**Download:** https://msty.app

### AnythingLLM (https://anythingllm.com)

A desktop and server application for local AI with document support. Connects to Ollama, LM Studio, or other local backends. Includes a built-in document viewer and RAG.

**Privacy features:**
- All processing local when using Ollama backend
- Documents never leave your machine
- Open source core
- No account required

**Install:**

```bash
# Download from https://anythingllm.com/download
# Or use Docker
docker run -d -p 3001:3001 --name anythingllm mintplexlabs/anythingllm:latest
```

### Olivaw (https://github.com/olivaw-ai/olivaw)

A minimal, privacy-focused local AI chat interface. Single binary, no dependencies, runs in terminal or as a simple web UI.

```bash
# Build from source
git clone https://github.com/olivaw-ai/olivaw.git
cd olivaw
cargo build --release
./target/release/olivaw
```

## Part 3: Privacy-Focused Utilities

### PrivateGPT (https://github.com/imartinez/privategpt)

Ask questions about your documents without sending them to any cloud service. Uses local embeddings and a local LLM via Ollama or llama.cpp.

```bash
pip install privategpt
privategpt ingest ./my-documents/
privategpt chat
```

All processing happens on your machine. Your documents never leave your computer.

### Ollama (Covered in separate guide)

Ollama is itself a privacy-focused tool. All models run locally. No cloud calls.

### LocalAI (https://localai.io)

A drop-in replacement for the OpenAI API that runs entirely locally. Point any OpenAI-compatible tool at `http://localhost:8080` and it routes to your local models.

```bash
docker run -d -p 8080:8080 --name localai -v ~/.localai/models:/models localai/localai:latest
```

Then configure your tools to use `http://localhost:8080/v1` as the API base with any dummy API key.

### Whisper.cpp (https://github.com/ggerganov/whisper.cpp)

Run speech-to-text entirely offline. Transcribe audio files or microphone input without sending audio to any cloud service.

```bash
git clone https://github.com/ggerganov/whisper.cpp.git
cd whisper.cpp
make
./main -m models/ggml-base.en.bin -f audio.wav
```

Models range from tiny (~39 MB) to large (~3 GB). All free, all local.

### Piper TTS (https://github.com/rhasspy/piper)

High-quality, local text-to-speech. Generate audio files from text without any cloud API.

```bash
pip install piper-tts
echo "Hello, this is a test." | piper --model en_US-lessac-medium.onnx --output_file test.wav
```

### Coqui TTS (Alternative)

Another open-source TTS option. Check the license on each model before commercial use.

## Part 4: Recommended Starter Stack

For a beginner on a budget, install these five free tools. Everything runs locally. Nothing costs money.

| Purpose | Tool | Download Size | RAM Needed |
|---------|------|---------------|------------|
| Model runner | Ollama | ~100 MB | 4 GB idle |
| Chat interface | LM Studio or Jan | ~200 MB | 4 GB idle |
| Small model | Qwen2.5-1.5B GGUF | ~0.9 GB | 2 GB |
| Medium model | Qwen2.5-7B GGUF | ~4.2 GB | 6 GB |
| Speech-to-text | Whisper.cpp base | ~150 MB | 1 GB |
| Text-to-speech | Piper | ~50 MB | 0.5 GB |

**Quick start commands:**

```bash
# 1. Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# 2. Pull a model
ollama pull qwen2.5:1.5b

# 3. Chat
ollama run qwen2.5:1.5b

# 4. Install Jan for a GUI
# Download from jan.ai

# 5. Try a prompt from the library
# Copy any prompt from awesome-chatgpt-prompts
```

## Part 5: Privacy Checklist

Before using any AI tool, verify:

- [ ] Does it require an account? (Avoid if possible)
- [ ] Does it send data to a cloud server? (Check settings)
- [ ] Can it work offline? (Test by disconnecting internet)
- [ ] Where are conversations stored? (Should be local files)
- [ ] Is the source code available? (Open source preferred)
- [ ] Are models downloaded to your machine? (Not streamed)
- [ ] Can you delete all data locally? (Yes, delete the folder)

## Summary

You do not need paid subscriptions or cloud accounts to use AI effectively. Combine Ollama or LM Studio for models, LM Studio or Jan for chat, awesome-chatgpt-prompts or Prompt-Engineering-Guide for prompts, and Whisper.cpp or Piper for voice. Everything listed here is free, open, and privacy-respecting. Download once, use forever.