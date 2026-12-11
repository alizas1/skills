# skills

Public [Cursor](https://cursor.com) and [Claude](https://docs.anthropic.com/en/docs/claude-code) skills for developer experience work and user testing, and for working with AI agents in general.

By [Aliza Solomon](https://www.linkedin.com/in/alizas/), alizasolomondx@gmail.com.

## Skills

| Skill | What it does |
|-------|----------------|
| [`api-friction-walkthrough`](api-friction-walkthrough/SKILL.md) | Reads integrator-facing docs/spec, picks 1–2 real use cases, checks the docs/spec against the use cases, and lists where someone would get stuck finishing them |
| [`user-test-plan`](user-test-plan/SKILL.md) | Writes a plan for testing anything with its real users: chooses the users and how each one behaves, writes down what should happen before anything runs, keeps the likely off-path moves from the agents playing the users, and records every step, confusion and wrong turn |
| [`docs-reader-walkthrough`](docs-reader-walkthrough/SKILL.md) | Walks changed docs pages like a first-time reader trying to finish a real task, and lists where someone would get confused or fail to finish. Works on any kind of docs page. Built on `api-friction-walkthrough` |
| [`handover`](handover/SKILL.md) | Moves work from one chat to a new one partway through. Writes a short handover file with where the work stands, what was approved and turned down, and every open question explained so it can be answered without the old chat open. The new chat reads that file first, and only what it points to |

More skills may land here over time. Each skill lives in its own folder with a `SKILL.md`.

## Quick start

1. Copy the skill folder you want into your agent skills directory (see install below).
2. In Cursor or Claude, ask for the skill by name and point it at what it should work on:

| Skill | Example ask |
|-------|-------------|
| `api-friction-walkthrough` | “Run an API friction walkthrough on https://developers.example.com.” |
| `docs-reader-walkthrough` | “Run a docs reader walkthrough on the pages I changed in this branch.” |
| `user-test-plan` | “Write a user test plan for our new onboarding flow. Our personas are in `research/personas.md`.” |
| `handover` | “Write a handover, this chat is getting long.” Then, in the new chat: “Pick up from the handover.” |

The first time `handover` runs, it asks where to save handover files, whether to keep them after use, which of your files to read, and when to offer itself. It saves the answers in `settings.md` next to the skill.

## Install

### Cursor

Copy the skill folder (for example `user-test-plan/`) to one of:

- **Project:** `.cursor/skills/<skill-name>/`
- **User (all projects):** `~/.cursor/skills/<skill-name>/`

Restart Cursor or start a new chat if the skill does not show up.

### Claude Code

Copy the skill folder to one of:

- **Project:** `.claude/skills/<skill-name>/`
- **User:** `~/.claude/skills/<skill-name>/`

Or clone this repo and symlink the folder into your skills path.

## What `api-friction-walkthrough` is good for

This is a free, lightweight review of up to 2 use cases as chosen by the agent (unless you provide your own). Different walkthroughs can surface different findings if the use cases or scope change.

It is relatively strong on **contradictions**:
- Contradictions between published artifacts (prose vs spec, sample vs schema, deprecated paths still documented)
- Places where a first-time integrator has to guess the happy path
- Obvious gaps

It is weaker on **absences**: undocumented steps or semantics, error behavior that is never specified, cross-surface gaps. It is also weak on finding the most important jobs to check. Those usually need a human review that traces the job across multiple surfaces.

This is not a deterministic OpenAPI check against a fixed signal set, or an AI-readiness assessment of the contract. It intentionally focuses on one specific facet of developer experience: the walkthrough.

If you want the fuller picture of how I evaluate APIs, see [dx-evaluation-framework](https://github.com/alizas1/dx-evaluation-framework) (essays + methodology).

## Attribution

Free to use and adapt. If you share or fork, keep attribution and link back to this repo.
