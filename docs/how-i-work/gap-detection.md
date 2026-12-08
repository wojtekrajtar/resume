# Finding documentation gaps from AI-assistant telemetry

## Problem

Customers increasingly ask an in-product AI assistant instead of searching the help center. When the documentation doesn't answer a question, that gap is invisible to the writer unless someone reports it.

## Approach

For a company hackathon, I built a documentation gap detector as a Claude Code command with a companion drafting skill. It's a seven-phase agentic pipeline:

1. Query the assistant's usage telemetry (KQL).
2. Flag sessions on six signals that suggest an unanswered question.
3. Cluster the flagged sessions by topic.
4. Match each cluster against existing articles.
5. Apply a quality gate.
6. Act: file a documentation ticket, draft an article stub, and record feedback.
7. Report the run.

## Guardrails

- Publishing stays human-gated; the pipeline drafts and files tickets but never publishes.
- I reduced false positives in three tuning rounds using real, de-identified samples.
- The command and skill live in a repository as the single source of truth.

## Result

The first production run over a month of usage data found two actionable gaps and filed the ticket automatically. Documentation work now starts from what users actually ask, not only from what gets reported.

## Tools

Claude Code · custom agent skills · KQL · Jira · Confluence
