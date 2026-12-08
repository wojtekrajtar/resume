# A release-notes pipeline

## Problem

Monthly release notes require sweeping Jira for everything that shipped, deciding what customers need to know, and writing it consistently. Done by hand, that's slow, and features are easy to miss.

## Approach

I built and maintain a small internal app, written with Claude, that:

1. sweeps Jira for the release,
2. sorts tickets against written inclusion rules, and
3. drafts the release-notes page in Confluence through an MCP connector.

For each release, the agent first gives a pre-publication analysis: ticket statuses, risks, and recommended inclusions. I approve or redirect, and only then does it write the draft. Changes to the app itself are made separately and handed over as precise, ready-to-apply prompts.

## Guardrails

- One editorial guidelines page serves both human editors and the app. It bans AI-sounding phrasing and ends with a self-check to run before handover.
- A search for forbidden terms runs before every push.
- Query logic is checked in Python, and write calls are confirmed after they run.

## Result

Release notes go out every month on a repeatable process. A separate gap check once found a shipped feature that had been left out of the notes and drafted the missing entry.

## Tools

Claude · React · MCP connectors (Jira, Confluence) · JQL · Python
