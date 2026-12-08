# About this site

This site is a small docs-as-code project. It's built the same way I'd set up documentation for a product team, so the setup is part of the portfolio. The source is in the [resume repository on GitHub](https://github.com/wojtekrajtar/resume).

## Stack

| Part | Tool |
| --- | --- |
| Generator | [Sphinx](https://www.sphinx-doc.org/) 9 |
| Markup | [MyST Markdown](https://myst-parser.readthedocs.io/) |
| Theme | [Furo](https://github.com/pradyunsg/furo), with [`sphinx-design`](https://sphinx-design.readthedocs.io/) for cards and grids |
| PDF | Sphinx single-page HTML build, rendered by [WeasyPrint](https://weasyprint.org/) |
| AI-readable output | [`sphinx-llm`](https://pypi.org/project/sphinx-llm/): `llms.txt` and a Markdown copy of each page |
| Hosting | GitHub Pages, deployed by GitHub Actions |

## One source, two outputs

`resume.md` is the only source of the resume. The HTML build renders it as a page on this site. The PDF build runs Sphinx with a `pdf` tag, which makes the resume the root document, excludes all other pages, and applies print styles. The site and the PDF can't drift apart.

## Checks on every change

Changes go through pull requests, and each pull request runs:

1. **Vale** with the Google style and a custom style that enforces my terminology and bans filler and AI-sounding phrasing.
2. **markdownlint** for consistent Markdown.
3. **A strict Sphinx build** (`-W`), so broken cross-references, missing files, and other warnings fail the build.
4. **A link check**, which also runs weekly.
5. **A PDF build**, uploaded as an artifact for review before merging.

## Working with agents

The repository includes instructions for AI coding agents:

- `AGENTS.md` sets the rules any agent must follow: draft first, never invent facts or metrics, mark unverified claims, keep confidential details out and run the checks before proposing a change.
- `CLAUDE.md` points Claude Code to those rules.
- A `resume-update` skill turns a work log into resume bullets and changelog entries under the same rules.

The Vale rules enforce the same style for people and agents, so an agent's draft is held to the same standard as mine.
