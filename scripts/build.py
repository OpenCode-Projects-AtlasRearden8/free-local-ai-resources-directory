#!/usr/bin/env python3
"""Build static HTML from Markdown content files."""

import os
import sys
import markdown
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content"
DOCS_DIR = ROOT / "docs"
TEMPLATES_DIR = ROOT / "templates"

# HTML5 template with CSS for a clean, beginner-friendly look
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | Free Local AI Resources</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header>
  <nav>
    <a href="index.html">Home</a>
    <span>|</span>
    <a href="ollama-setup.html">Ollama Setup</a>
    <span>|</span>
    <a href="model-directories.html">Model Directories</a>
    <span>|</span>
    <a href="prompt-libraries-privacy-tools.html">Prompt Libraries &amp; Privacy Tools</a>
  </nav>
</header>
<main>
{content}
</main>
<footer>
  <p>&copy; 2026 Asdale Dynamics, LLC. All resources listed are genuinely free&mdash;no paid tiers, no trialware.</p>
</footer>
</body>
</html>"""

INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Free Local AI Resources Directory</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header>
  <nav>
    <a href="index.html">Home</a>
    <span>|</span>
    <a href="ollama-setup.html">Ollama Setup</a>
    <span>|</span>
    <a href="model-directories.html">Model Directories</a>
    <span>|</span>
    <a href="prompt-libraries-privacy-tools.html">Prompt Libraries &amp; Privacy Tools</a>
  </nav>
</header>
<main>
<h1>Free Local AI Resources Directory</h1>
<p>A curated collection of genuinely free local AI resources for people exploring
AI on a budget. No paid tiers, no trialware, no mandatory accounts. Everything
runs on your own computer.</p>

<h2>Guides</h2>
<ul>
{guide_links}
</ul>

<h2>What You'll Find Here</h2>
<ul>
<li><strong>Ollama Setup Guide</strong> &mdash; Install and run LLMs locally on macOS, Linux, or Windows</li>
<li><strong>Free Model Directories</strong> &mdash; GGUF collections, Hugging Face filters, and hardware-specific model tables</li>
<li><strong>Prompt Libraries &amp; Privacy Tools</strong> &mdash; Free prompt templates and privacy-first interfaces that work offline</li>
</ul>

<h2>About</h2>
<p>Published by Asdale Dynamics, LLC (Indiana, formed October 2026). Beginner-friendly AI education,
books, and guides. All resources in this directory are free to download, free to run locally, and
free for commercial use under their respective licenses.</p>
</main>
<footer>
  <p>&copy; 2026 Asdale Dynamics, LLC. All resources listed are genuinely free&mdash;no paid tiers, no trialware.</p>
</footer>
</body>
</html>"""

CSS = """/* Free Local AI Resources - Simple, clean styles */
* { box-sizing: border-box; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  line-height: 1.6;
  color: #333;
  max-width: 800px;
  margin: 0 auto;
  padding: 0 1rem;
}
header {
  border-bottom: 1px solid #ddd;
  padding: 1rem 0;
  margin-bottom: 2rem;
}
nav a {
  color: #0366d6;
  text-decoration: none;
  margin-right: 0.5rem;
}
nav a:hover { text-decoration: underline; }
nav span { color: #999; margin: 0 0.25rem; }
main { padding-bottom: 3rem; }
h1 { font-size: 2rem; margin-top: 0; }
h2 { font-size: 1.5rem; border-bottom: 1px solid #eee; padding-bottom: 0.5rem; }
h3 { font-size: 1.25rem; }
code {
  background: #f6f8fa;
  padding: 0.2rem 0.4rem;
  border-radius: 4px;
  font-family: "SFMono-Regular", Consolas, "Liberation Mono", monospace;
  font-size: 0.9em;
}
pre {
  background: #f6f8fa;
  border: 1px solid #e1e4e8;
  border-radius: 6px;
  padding: 1rem;
  overflow-x: auto;
}
pre code { padding: 0; background: transparent; font-size: 0.9em; }
ul { padding-left: 1.5rem; }
li { margin-bottom: 0.4rem; }
table { border-collapse: collapse; width: 100%; margin: 1rem 0; }
th, td { border: 1px solid #ddd; padding: 0.5rem; text-align: left; }
th { background: #f6f8fa; }
footer {
  border-top: 1px solid #ddd;
  padding: 1rem 0;
  margin-top: 3rem;
  font-size: 0.9rem;
  color: #666;
  text-align: center;
}
a { color: #0366d6; }
a:hover { text-decoration: underline; }
"""


def md_to_html(md_path: Path) -> str:
    """Convert a Markdown file to HTML body content."""
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc"])
    html = md.convert(md_path.read_text(encoding="utf-8"))
    return html


def build():
    DOCS_DIR.mkdir(exist_ok=True)

    # Write CSS
    (DOCS_DIR / "style.css").write_text(CSS, encoding="utf-8")

    # Find all Markdown files in content/
    md_files = sorted(CONTENT_DIR.glob("*.md"))

    # Build individual pages
    pages = []
    for md_file in md_files:
        stem = md_file.stem
        title = stem.replace("-", " ").title()
        body = md_to_html(md_file)
        html = HTML_TEMPLATE.format(title=title, content=body)
        out_path = DOCS_DIR / f"{stem}.html"
        out_path.write_text(html, encoding="utf-8")
        pages.append((stem, title, out_path.name))
        print(f"Built: {md_file.name} -> {out_path.name}")

    # Build index page
    guide_links = ""
    for stem, title, filename in pages:
        guide_links += f'  <li><a href="{filename}">{title}</a></li>\n'

    index_html = INDEX_TEMPLATE.format(guide_links=guide_links)
    (DOCS_DIR / "index.html").write_text(index_html, encoding="utf-8")
    print(f"Built: index.html")

    print(f"\nBuild complete. {len(pages)} pages + index in {DOCS_DIR}/")


if __name__ == "__main__":
    build()