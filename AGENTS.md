# Instructions for AI agents

These rules apply to any AI agent (Claude Code, Codex, Copilot, or others) that works in this repository. They mirror how I work with agents on production documentation.

## What this repository is

A personal resume and portfolio site. It's built with Sphinx and MyST Markdown. The content is public. `docs/resume.md` is the single source for both the resume page and the resume PDF.

## Ground rules

1. **Propose, don't publish.** Work on a branch and open a pull request. Never push to `main`, never merge, and never create tags or releases unless explicitly asked.
2. **Never invent facts.** Don't add employers, dates, responsibilities, tools, metrics, or outcomes that aren't in the source material the user gave you. If a bullet needs a number you don't have, write `[metric needed: <what to measure>]`. The Vale rule `Rajtar.Metrics` blocks placeholders like this from being merged, so they can't be published by accident.
3. **Flag uncertainty.** If you aren't sure that a claim is accurate, say so in the pull request description, not in the content.
4. **Keep confidential details out.** No customer names, internal tool names, internal URLs, screenshots of internal systems, code from private repositories, or internal figures. Describe internal tools by what they do. No postal address or phone number.
5. **Ask before changing existing text.** Make only the changes the user asked for. Don't reword, shorten, condense, merge, reorder, or remove any of the user's existing text, and don't make stylistic changes to it (punctuation, dash style, terminology, verb choice), without the user's approval. This applies even when a linter suggests the change.
   - List every change you'd like to make beyond the request, with the original and the proposed wording, and wait for approval before applying it.
   - If a requested change can't be made without touching other text (for example, the PDF no longer fits on two pages), stop and ask how to proceed.

## Style

- US English, following the Google developer documentation style guide, with Oxford commas.
- Sentence-case headings. Job titles and proper names keep their capitals.
- Resume bullets start with a verb: present tense for the current role, past tense for earlier roles.
- Plain, specific language. The words listed in `.vale/styles/Rajtar/Filler.yml` aren't allowed.
- No exclamation points and no emojis.
- Date ranges use an en dash with no spaces: `2022–2025`, `April 2025–present`.

## MyST conventions

- Put block attributes such as `{.resume-meta}` on the line **before** the paragraph they style.
- Use colon fences (`:::`) for directives that contain Markdown.
- Use `{only} not pdf` for content that should appear on the website but not in the PDF.
- New portfolio pages start from `docs/portfolio/_template.md` and need a card in `docs/portfolio/index.md` and an entry in its toctree.

## Before you open a pull request

Run these, and fix everything they report:

```sh
make lint   # Vale and markdownlint
make site   # strict Sphinx build (-W) and PDF
```

If you changed `docs/resume.md`, check that the PDF still fits on two pages, and say in the pull request whether it does.

In the pull request description, confirm that existing text was changed only where requested or approved, and list any approved changes.

Add a line under an "Unreleased" heading in `docs/changelog.md` that describes the change for a reader of the site.
