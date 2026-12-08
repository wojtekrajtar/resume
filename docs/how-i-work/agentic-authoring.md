# Ticket-driven authoring with agents

## Problem

As the only writer, I receive documentation work as Jira tickets for shipped or upcoming features. Each ticket links to specifications, comments and related tickets spread across Jira and Confluence. Early on, I used single AI requests to edit live pages directly. One of those edits silently dropped a page's images, which showed that the speed wasn't worth the risk.

## Approach

I rebuilt the work as a multi-step, tool-driven workflow:

1. The agent reads the ticket, linked tickets, comments, and specifications through MCP connectors to Jira and Confluence.
2. It drafts the article or update into a separate drafts area, never into the live page.
3. Every claim it couldn't verify gets a visible warning directly under the paragraph that contains it.
4. I review, resolve the warnings, and approve.
5. For updates to existing pages, the agent edits the page's structured format (Atlassian Document Format) and produces a programmatic diff, so I can confirm that only the intended changes go in.

For work that spans several sessions, a state page for each ticket records settled decisions, open questions, and next steps. A new session starts from that page instead of from memory.

## Guardrails

- Reusable agent skills and project instructions hold the writing rules, style rules, verification standards, and a list of things never to mention.
- Live pages change only after a fresh read, a diff, and my explicit approval.
- Image and alt text attributes are preserved by rule. That rule once stopped a full-page rewrite that would have lost curated alt text.

## Result

Drafting time goes into the parts that need a writer: structure, accuracy, and the reader's task. The same guardrails make the workflow repeatable across dozens of tracked documentation items.

## Tools

Claude · MCP connectors (Jira, Confluence) · Python for structured-content patches · custom agent skills
