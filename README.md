# Free Local AI Resources Directory

A curated collection of genuinely free local AI resources for people exploring
AI on a budget. No paid tiers, no trialware, no mandatory accounts. Everything
runs on your own computer.

Published by **Asdale Dynamics, LLC** (Indiana, formed October 2026) — beginner-friendly AI education, books, and guides.

## What's Inside

- **Ollama Setup Guide** — Install and run LLMs locally on macOS, Linux, or Windows
- **Free Model Directories** — GGUF collections, Hugging Face filters, and hardware-specific model tables
- **Prompt Libraries & Privacy Tools** — Free prompt templates and privacy-first interfaces that work offline

## Usage

### Build the static HTML site

Prerequisites: Python 3.8+ with the `markdown` package installed.

```bash
# Clone or download this repository, then enter the folder
cd free-local-ai-resources-directory

# Install the markdown Python package (one-time setup)
pip install markdown

# Run the build script
python scripts/build.py

# Open the site in your browser
open docs/index.html
# or on Linux:
xdg-open docs/index.html
# or on Windows (PowerShell):
Start-Process docs/index.html
```

### Read the guides directly

Each guide is available as Markdown in the `content/` folder:

- `content/ollama-setup.md` — Ollama installation and first model
- `content/model-directories.md` — GGUF collections and free model sources
- `content/prompt-libraries-privacy-tools.md` — Prompt templates and privacy tools

### Run Ollama locally

After reading the Ollama setup guide, you can start using local AI in minutes:

```bash
# Install Ollama (Linux)
curl -fsSL https://ollama.com/install.sh | sh

# Pull a small, fast model (about 2 GB)
ollama pull qwen2.5:1.5b

# Start chatting
ollama run qwen2.5:1.5b
```

## Project Structure

```
free-local-ai-resources-directory/
├── idea.md                 # Project idea and verdict
├── README.md               # This file
├── LICENSE                 # MIT License
├── STATUS.md               # Build and verification status
├── content/                # Markdown source files
│   ├── ollama-setup.md
│   ├── model-directories.md
│   └── prompt-libraries-privacy-tools.md
├── scripts/                # Build scripts
│   └── build.py            # Markdown to HTML converter
├── docs/                   # Built static HTML output
│   ├── index.html
│   ├── ollama-setup.html
│   ├── model-directories.html
│   ├── prompt-libraries-privacy-tools.html
│   └── style.css
└── tests/                  # Automated tests
    └── test_build.py
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

## About Asdale Dynamics, LLC

Asdale Dynamics, LLC is an Indiana company founded by Dylan Asdale, a registered
nurse turned AI author and founder. His book *The Massive AI Manual* and hub site
dylanasdale.github.io explain AI "like a friend would": plain English, step by step,
never condescending. This directory is part of the LLC's mission to publish
beginner-friendly AI education and practical tools.