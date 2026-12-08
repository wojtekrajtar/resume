# Wojciech Rajtar: resume and portfolio

Source for [wojtekrajtar.github.io/resume](https://wojtekrajtar.github.io/resume/), a resume and portfolio built as a docs-as-code project.

## Stack

- [Sphinx](https://www.sphinx-doc.org/) with [MyST Markdown](https://myst-parser.readthedocs.io/) and the [Furo](https://github.com/pradyunsg/furo) theme
- [WeasyPrint](https://weasyprint.org/) for the resume PDF, built from the same `docs/resume.md`
- [Vale](https://vale.sh/) and [markdownlint](https://github.com/DavidAnson/markdownlint-cli2) for style and Markdown checks
- GitHub Actions for checks and deployment to GitHub Pages

## Build locally

You need Python 3.12 or later, Node.js (for markdownlint), [Vale](https://vale.sh/docs/install), and the WeasyPrint [system libraries](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html) (Pango).

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

make site       # HTML site and PDF in _build/html
make live       # preview with live reload at http://127.0.0.1:8000
make lint       # Vale and markdownlint
make linkcheck  # external links
```

Optionally, install the Git hooks so that the checks run before each commit:

```sh
pip install pre-commit
pre-commit install
```

## Repository layout

| Path | Contents |
| --- | --- |
| `docs/` | Site sources (MyST Markdown) and `conf.py` |
| `docs/_static/` | CSS for the site (`custom.css`) and the PDF (`pdf.css`), fonts |
| `docs/portfolio/_template.md` | Template for new portfolio pages |
| `tools/build_pdf.py` | Renders the resume to PDF with WeasyPrint |
| `.vale/styles/Rajtar/` | Custom Vale rules: filler words, terminology, unresolved placeholders |
| `.github/workflows/docs.yml` | Lint, build, link check, and deployment |
| `AGENTS.md`, `CLAUDE.md` | Instructions for AI coding agents |
| `.claude/skills/` | Reusable agent skills for this repository |

## Contributing changes

All changes go through pull requests to `main`. A pull request can be merged when the **Lint** and **Build** checks pass. Merging deploys the site.

Releases are tagged `vX.Y.Z`, with an entry in `docs/changelog.md`. The release workflow attaches the resume PDF to the GitHub release.

## License

The build configuration and tooling are licensed under the Apache License 2.0 (see `LICENSE`). The Inter font is licensed under the SIL Open Font License (see `docs/_static/fonts/OFL.txt`). The resume and portfolio content is © Wojciech Rajtar.
