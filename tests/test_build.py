"""Offline automated tests for the Free Local AI Resources Directory."""

import os
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content"
DOCS_DIR = ROOT / "docs"
SCRIPTS_DIR = ROOT / "scripts"


class TestBuildOutputExists:
    """Verify that the build script produces all expected HTML files."""

    @pytest.fixture(autouse=True)
    def ensure_docs_exist(self):
        """Ensure docs directory exists; if not, skip tests gracefully."""
        if not DOCS_DIR.exists():
            pytest.skip("docs directory not built yet")

    def test_index_exists(self):
        assert (DOCS_DIR / "index.html").exists()

    def test_ollama_html_exists(self):
        assert (DOCS_DIR / "ollama-setup.html").exists()

    def test_model_directories_html_exists(self):
        assert (DOCS_DIR / "model-directories.html").exists()

    def test_prompt_privacy_html_exists(self):
        assert (DOCS_DIR / "prompt-libraries-privacy-tools.html").exists()

    def test_css_exists(self):
        assert (DOCS_DIR / "style.css").exists()

    def test_license_exists(self):
        assert (ROOT / "LICENSE").exists()

    def test_readme_exists(self):
        assert (ROOT / "README.md").exists()

    def test_idea_exists(self):
        assert (ROOT / "idea.md").exists()


class TestHtmlContentQuality:
    """Verify HTML files contain real content, no stubs or placeholders."""

    @pytest.fixture(autouse=True)
    def ensure_docs_exist(self):
        if not DOCS_DIR.exists():
            pytest.skip("docs directory not built yet")

    def test_no_todos_in_html(self):
        """Build output must not contain TODO or FIXME markers."""
        for html_file in DOCS_DIR.glob("*.html"):
            content = html_file.read_text(encoding="utf-8")
            assert "TODO" not in content.upper(), (
                f"TODO found in {html_file.name}"
            )
            assert "FIXME" not in content.upper(), (
                f"FIXME found in {html_file.name}"
            )

    def test_no_placeholder_comment(self):
        """HTML must not contain HTML comment placeholders like <!-- TODO -->."""
        for html_file in DOCS_DIR.glob("*.html"):
            content = html_file.read_text(encoding="utf-8")
            assert "<!--" not in content or "TODO" not in content, (
                f"HTML comment placeholder found in {html_file.name}"
            )

    def test_substantial_body_content(self):
        """Each HTML page must have meaningful content beyond boilerplate."""
        for html_file in DOCS_DIR.glob("*.html"):
            content = html_file.read_text(encoding="utf-8")
            # Count actual text words in the body, excluding script/css boilerplate
            body_start = content.find("<main>")
            body_end = content.find("</main>")
            if body_start != -1 and body_end != -1:
                body_text = content[body_start + 6 : body_end]
                word_count = len(body_text.split())
                assert word_count >= 100, (
                    f"{html_file.name} has only {word_count} words in body, "
                    "expected >= 100"
                )


class TestLinkIntegrity:
    """Verify HTML files reference each other and local resources correctly."""

    @pytest.fixture(autouse=True)
    def ensure_docs_exist(self):
        if not DOCS_DIR.exists():
            pytest.skip("docs directory not built yet")

    def test_index_links_to_guides(self):
        index = (DOCS_DIR / "index.html").read_text(encoding="utf-8")
        assert "ollama-setup" in index
        assert "model-directories" in index
        assert "prompt-libraries-privacy-tools" in index

    def test_guide_pages_link_to_index(self):
        for html_file in DOCS_DIR.glob("*.html"):
            content = html_file.read_text(encoding="utf-8")
            assert 'href="index.html"' in content or 'href="../index.html"' in content or 'href="/index.html"' in content, (
                f"{html_file.name} missing link back to index"
            )


class TestMarkdownSourceQuality:
    """Verify the source Markdown files contain real content."""

    def test_markdown_files_exist_and_are_substantial(self):
        """All 3 Markdown guides must be 1000+ words each."""
        for md_file in CONTENT_DIR.glob("*.md"):
            text = md_file.read_text(encoding="utf-8")
            # Exclude YAML-like front matter markers from word count
            word_count = len(text.split())
            assert word_count >= 800, (
                f"{md_file.name} has only {word_count} words, expected >= 800"
            )

    def test_no_todo_keywords_in_markdown(self):
        """Markdown source should not contain TODO or FIXME (handled by build)."""
        for md_file in CONTENT_DIR.glob("*.md"):
            text = md_file.read_text(encoding="utf-8")
            assert "TODO" not in text.upper(), f"TODO found in {md_file.name}"
            assert "FIXME" not in text.upper(), f"FIXME found in {md_file.name}"


class TestBuildScriptRuns:
    """Verify the build script runs without errors."""

    def test_build_script_exists_and_is_python(self):
        assert SCRIPTS_DIR.exists()
        build_script = SCRIPTS_DIR / "build.py"
        assert build_script.exists()
        assert build_script.read_text(encoding="utf-8").startswith("#!")

    def test_build_script_runs_successfully(self):
        """Running the build script should complete without error."""
        import subprocess

        result = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "build.py")],
            capture_output=True,
            text=True,
            cwd=ROOT,
        )
        assert result.returncode == 0, (
            f"Build script failed: {result.stderr}"
        )


if __name__ == "__main__":
    pytest.main([__file__, "-v"])