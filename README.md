# Free Local AI Resources Directory

A friendly, curated collection of genuinely free local AI resources for anyone who wants to run AI on their own computer without paying a dime. No paid tiers, no trialware, no mandatory accounts, no credit cards required. Everything here runs locally on your hardware.

Published by **Asdale Dynamics, LLC** (Indiana, formed October 2026) — beginner-friendly AI education, books, and guides.

This directory is for people exploring local AI on a budget. If you've ever searched scattered forums for free AI tools or paid $200+ for a course just to learn how to run a model locally, this is for you.

## What's Inside

| Guide | What You'll Learn |
|-------|-------------------|
| [Ollama Setup Guide](docs/ollama-setup.html) | Install Ollama on macOS, Linux, or Windows, download your first model, and start chatting locally — all from your terminal |
| [Free Model Directories](docs/model-directories.html) | Where to find free GGUF models, how to filter Hugging Face for genuinely free downloads, and which models fit your computer's RAM |
| [Prompt Libraries & Privacy Tools](docs/prompt-libraries-privacy-tools.html) | Free prompt templates you can copy and paste, plus privacy-first interfaces that work entirely offline |

All three guides are also available as Markdown source files in the `content/` folder if you prefer to read them directly.

## Usage

### Build the static HTML site

Prerequisites: Python 3.8+ and the `markdown` package.

```bash
# Step 1: Enter the project folder
cd free-local-ai-resources-directory

# Step 2: Install the markdown Python package (one-time setup)
pip install markdown

# Step 3: Run the build script
python scripts/build.py

# Step 4: Open the site in your browser
# On macOS:
open docs/index.html
# On Linux:
xdg-open docs/index.html
# On Windows (PowerShell):
Start-Process docs/index.html
```

This converts the Markdown guides in `content/` into clean, static HTML pages in `docs/`. No server required — just open `docs/index.html` in your browser.

### Read the guides directly

Each guide is available as Markdown:

- `content/ollama-setup.md` — Ollama installation and first model
- `content/model-directories.md` — GGUF collections and free model sources
- `content/prompt-libraries-privacy-tools.md` — Prompt templates and privacy-first tools

### Run your first local model (3 commands)

After reading the Ollama setup guide, here's the fastest way to get started:

```bash
# Step 1: Install Ollama (Linux)
curl -fsSL https://ollama.com/install.sh | sh

# Step 2: Pull a small, fast model (about 2 GB, runs on 8 GB RAM)
ollama pull qwen2.5:1.5b

# Step 3: Start chatting
ollama run qwen2.5:1.5b
```

That's it. Everything runs on your computer. No cloud account, no API key, no monthly bill.

## Project Structure

```
free-local-ai-resources-directory/
├── idea.md                 # Project idea and build verdict
├── README.md               # This file
├── LICENSE                 # MIT License
├── STATUS.md               # Build and verification status
├── content/                # Markdown source files (guides)
│   ├── ollama-setup.md
│   ├── model-directories.md
│   └── prompt-libraries-privacy-tools.md
├── scripts/                # Build scripts
│   └── build.py            # Converts Markdown to static HTML
├── docs/                   # Built static HTML output (ready to browse)
│   ├── index.html
│   ├── ollama-setup.html
│   ├── model-directories.html
│   ├── prompt-libraries-privacy-tools.html
│   └── style.css
└── tests/                  # Automated tests (run offline with pytest)
    └── test_build.py
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

## About Asdale Dynamics, LLC

Asdale Dynamics, LLC is an Indiana company founded by Dylan Asdale, a registered nurse turned AI author and founder. His book *The Massive AI Manual* and hub site dylanasdale.github.io explain AI "like a friend would": plain English, step by step, never condescending.

This directory is part of the LLC's mission to publish beginner-friendly AI education and practical tools. Everything here is genuinely free — no paid tiers, no trialware, no upsells. If you find it helpful, you're welcome to share it with anyone who needs it.