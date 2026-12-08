# Verifying documentation against source code

## Problem

Specifications go stale. A feature often ships with small differences from its spec, and asking R&D every time slows releases down and uses engineers' time.

## Approach

I use two tools in a loop:

1. In a chat with Claude, I identify the open questions in a draft. Claude writes a read-only prompt for Claude Code that asks for file paths and line numbers as evidence and requires unresolved items to be flagged, not guessed.
2. Claude Code runs that prompt against the product's source repositories.
3. The findings come back to the chat. The draft is re-checked for edits made in the meantime and then revised.

When code isn't the best source of truth, I design a small live test instead. For example, a structured four-formula test in Excel on a live connection settled a sorting-behavior question without waiting for R&D.

## Guardrails

- Repository access is read-only; the documentation side doesn't change code.
- Every answer must cite file paths and line numbers, or be marked unresolved.

## Result

This catches concrete errors before customers see them. On one pair of function reference pages, it found a wrong license module name and corrected the documented output structure.

## Tools

Claude · Claude Code · Git repositories · Excel
