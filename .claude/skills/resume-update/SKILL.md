---
name: resume-update
description: Turn a work inventory, performance-review notes, or a list of accomplishments into conservative resume and changelog updates for this site. Use when the user provides new work history and asks to update the resume.
---

# Resume update

Use this skill to update `docs/resume.md` (and, where it fits, a "How I work" case study) from source material the user gives you: a work inventory, self-assessment notes, or a list of accomplishments.

## Inputs

- The source material, pasted or as a file path.
- Optionally, a target job posting. Use it to choose which skills to bring forward, never to invent experience.

## Steps

1. **Read the rules.** Read `AGENTS.md`. Its ground rules override anything in this skill.
2. **Inventory the evidence.** For each item in the source, note the claim, the evidence for it (strong, moderate, or weak), and whether it can be made public. Drop anything confidential (see AGENTS.md, rule 4).
3. **Map to the resume.** For each public item with strong or moderate evidence, decide whether it:
   - strengthens an existing bullet (preferred),
   - needs a new bullet, or
   - belongs only in a case study or in the skills list.
4. **Get approval for changes to existing text.** If an item would change an existing bullet, show the original and proposed wording and wait for approval before editing.
5. **Draft the new bullets.** One line of action, method, and result. Start with a verb. Use numbers only if the source contains them; otherwise write `[metric needed: …]`.
6. **Update the changelog.** Add an entry under "Unreleased" in `docs/changelog.md`.
7. **Check.** Run `make lint` and `make site`. Open `_build/pdf/Wojciech-Rajtar-CV.pdf` and confirm that it's still two pages or fewer.
8. **Report.** In the pull request description, list:
   - each bullet you added or changed, with the item from the source that supports it,
   - the items you left out, and why,
   - any remaining `[metric needed]` placeholders.

## Don't

- Reword, shorten, merge, or remove existing bullets without approval. Propose those changes as a list (original and proposed wording) and wait for a reply. See AGENTS.md, rule 5.
- Rewrite sections that the source material doesn't touch.
- Turn a team result into a personal one, or an idea into a shipped feature.
- Add tools to the skills list that the source doesn't show being used.
