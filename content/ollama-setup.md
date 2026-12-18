# Ollama Setup Guide for Beginners

Ollama is free, open-source software that lets you run large language models (LLMs) locally on your own computer. No account required, no monthly subscription, no API keys, and no data leaves your machine. This guide walks you through installing Ollama, downloading your first model, and using it from the command line and from a simple web interface.

## What Ollama Is (and Isn't)

Ollama is a tool that downloads and runs LLM models entirely on your hardware. It handles the heavy lifting of model management, so you don't need to know Python, Docker, or GPU programming to get started. It works on macOS, Linux, and Windows.

Ollama is not a cloud service. It does not send your prompts to a remote server. It does not require a credit card. It does not have a "premium tier" that unlocks bigger models. Everything you download through Ollama is yours to keep and use forever.

## Who This Guide Is For

This guide is for beginners who want to run AI models locally without paying for subscriptions or cloud credits. It assumes no prior experience with command-line tools, Python, or machine learning. If you can open a terminal and type a command, you can follow along.

## Step 1: Check Your Hardware

Before installing Ollama, verify that your computer meets the minimum requirements. You need:

- At least 8 GB of RAM (16 GB recommended for larger models)
- About 10-20 GB of free disk space per model
- A 64-bit operating system

You do not need a powerful GPU. Ollama works fine on CPU alone, though models run slower without one. If you have an NVIDIA GPU with CUDA support, Ollama can use it automatically for faster inference.

### Checking RAM on Linux

Open a terminal and run:

```bash
free -h
```

Look at the `Mem:` line. The `available` column shows how much memory is free. If it shows 8G or more, you are good to go.

### Checking Disk Space on Linux

```bash
df -h /
```

Look at the `Avail` column on the root filesystem. You need at least 20 GB free to install Ollama and download a couple of models.

### Checking RAM on macOS

Click the Apple menu, then "About This Mac," then look at the Memory line. Or run:

```bash
sysctl -n hw.memsize
```

Divide the number by 1024^3 to get GB.

### Checking Disk Space on macOS

```bash
df -h /
```

### Checking RAM on Windows

Open PowerShell and run:

```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object TotalPhysicalMemory
```

Divide the result by 1GB to get the total in gigabytes.

## Step 2: Install Ollama

### Installing on Linux

Ollama provides an official install script for Linux. Open a terminal and run:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

This script downloads the Ollama binary, sets up a system service, and creates the necessary user permissions. After it finishes, Ollama starts automatically as a background service.

Verify the installation:

```bash
ollama --version
```

You should see a version number like `ollama version 0.5.0`.

### Installing on macOS

Download Ollama from https://ollama.com/download. Drag the Ollama app to your Applications folder, then launch it. Ollama runs in your menu bar and starts a local server on port 11434.

Verify from Terminal:

```bash
ollama --version
```

### Installing on Windows

Download the Windows installer from https://ollama.com/download. Run the installer and follow the prompts. Ollama installs as a Windows service and adds itself to your PATH.

Verify from PowerShell:

```powershell
ollama --version
```

## Step 3: Download Your First Model

Ollama works by downloading model files (called "weights") and running them locally. Models come in different sizes, measured in parameters (e.g., 7B, 13B, 70B). Bigger models are smarter but need more RAM and disk space.

For beginners on a budget computer, start with a small model:

```bash
ollama pull llama3.2:3b
```

This downloads the Llama 3.2 3-billion-parameter model, which is about 2 GB and runs well on machines with 8 GB of RAM.

Other good starter models:

- `ollama pull phi3:mini` - Microsoft's Phi-3 mini, about 2.3 GB, very capable for its size
- `ollama pull gemma2:2b` - Google's Gemma 2 2B, about 1.6 GB, fast on CPU
- `ollama pull qwen2.5:1.5b` - Qwen2.5 1.5B, about 0.9 GB, excellent for very limited hardware

To see all models available through Ollama, visit https://ollama.com/library. Every model listed there is free to download and run locally.

List your downloaded models:

```bash
ollama list
```

## Step 4: Run a Model

Once you have downloaded a model, you can chat with it directly in your terminal:

```bash
ollama run llama3.2:3b
```

Type your message and press Enter. The model responds locally, on your machine. Type `/bye` to exit.

Example session:

```
>>> Explain quantum computing like I'm five.
Quantum computing is like having a magic coin that can be heads AND tails at the same time...
```

## Step 5: Use Ollama with a Web Interface

If you prefer a chat-like interface instead of the terminal, Ollama works with several free frontends.

### Open WebUI

Open WebUI is a popular, self-hosted web interface for Ollama. It looks like ChatGPT but runs entirely locally.

Install with Docker:

```bash
docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway -v open-webui:/app/backend/data --name open-webui --restart always ghcr.io/open-webui/open-webui:main
```

Then open http://localhost:3000 in your browser.

If you don't use Docker, you can also run Open WebUI with Python:

```bash
pip install open-webui
open-webui serve
```

### Other Free Frontends

- **Enchanted** (macOS/iOS): A native app for Ollama, free and open source
- **Msty**: Cross-platform desktop app with a free tier for local models
- **LlamaChat**: macOS app for running local models

## Step 6: Using Ollama with Other Tools

Ollama exposes a simple HTTP API at `http://localhost:11434`. Any tool that supports OpenAI-compatible APIs can work with Ollama by pointing the base URL to your local Ollama instance.

Example: using `curl` to send a prompt:

```bash
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.2:3b",
  "prompt": "What is the capital of Indiana?",
  "stream": false
}'
```

This returns a JSON response with the model's answer. No API key needed.

## Managing Models

Remove a model you no longer need:

```bash
ollama rm llama3.2:3b
```

Copy a model to create a variant:

```bash
ollama cp llama3.2:3b my-llama
```

Create a custom model from a Modelfile:

```modelfile
FROM llama3.2:3b
SYSTEM You are a helpful assistant who speaks like a friendly nurse.
```

```bash
ollama create friendly-nurse -f Modelfile
ollama run friendly-nurse
```

## Troubleshooting

### "Connection refused" error

Make sure Ollama is running. On Linux:

```bash
systemctl status ollama
```

On macOS, check the Ollama icon in your menu bar. On Windows, check the system tray.

### Model runs very slowly

If you are running on CPU only, expect 1-3 tokens per second on an 8 GB RAM machine. Close other applications to free up memory. Consider using a smaller model like `qwen2.5:1.5b` or `gemma2:2b`.

### "Not enough memory" error

Your model is too large for your available RAM. Try a smaller model:

```bash
ollama pull qwen2.5:0.5b
```

### Updating Ollama

Re-run the install script on Linux:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

On macOS and Windows, download the latest installer from https://ollama.com/download.

## Where to Find More Free Models

The Ollama model library at https://ollama.com/library lists hundreds of free models. Filter by size to find ones that fit your hardware. All models in the library are free to download and run locally—there are no paid models in Ollama's official library.

## Privacy and Safety

Because Ollama runs entirely on your computer, your conversations never leave your machine. No company sees your prompts. No data is used to train future models. This makes Ollama ideal for sensitive writing, personal journaling, or work with confidential information.

However, remember that local models can still make mistakes or generate incorrect information. Always verify important facts, especially for health, legal, or financial decisions.

## Summary

Ollama makes local AI accessible to anyone with a computer and an internet connection for the initial download. Install it, pull a small model like `llama3.2:3b`, and start chatting privately and for free. No accounts, no subscriptions, no API keys.