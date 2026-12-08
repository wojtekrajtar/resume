# Changelog

Release notes for this resume and site. Versions follow [semantic versioning](https://semver.org/): a major version for a new structure, a minor version for new content and a patch for fixes.

## 1.1.1 (December 2026)

### Fixed

- Restored the original wording of the Antmicro and Velixo bullets, the profile, education, and working-style skills, which had been shortened during the conversion to the site.
- Restored the UX writing and HTML/CSS bullet for Velixo.
- Tightened the PDF margins and type size so the full wording still fits on two pages.

## 1.1.0 (December 2026)

### Changed

- Grouped the Velixo bullets under four themes: documentation ownership and quality, agentic documentation workflows, release documentation and docs operations, and collaboration and leadership.

## 1.0.0 (December 2026)

### New

- Rebuilt the site with Sphinx 9, MyST Markdown, and the Furo theme.
- Added **How I work**, with four case studies of agentic documentation workflows.
- Added a **Portfolio** section with a card layout and a template for new samples.
- The resume PDF is now built from the same source as the resume page.
- Added `llms.txt` and Markdown copies of each page for AI tools.

### Changed

- Updated the resume with agentic and docs-as-code work at Velixo.
- Grouped skills and tools by category.
- Removed postal address and phone number from the public version.

### Infrastructure

- Every pull request is checked with Vale, markdownlint and a strict Sphinx build (warnings fail the build).
- Links are checked weekly and on every pull request.
- Deployment to GitHub Pages runs from `main` through GitHub Actions.
