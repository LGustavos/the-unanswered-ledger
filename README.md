# The Unanswered Ledger

An AI-assisted documentary production system for evidence-led mystery videos. Built for Claude Code, Python 3.11+, and FFmpeg.

**Editorial promise:** Real mysteries. Evidence. Questions that remain.

## What it does

- Coordinates specialist Claude Code agents for research, fact-checking, storytelling, visuals, audio, editing, and publishing.
- Keeps a claim ledger and source register for every episode.
- Creates a repeatable episode workspace with human approval gates.
- Validates production assets and renders a basic narrated video with FFmpeg.
- Prepares publishing metadata without automatically uploading or publishing.

This is a production assistant, not an autonomous publisher. A human must approve factual claims, rights, final export, and publication.

## Requirements

- Claude Code (current version; project-level `.claude/` configuration)
- Python 3.11+
- FFmpeg available on PATH for rendering
- Optional: a TTS provider, image-generation provider, stock-media service, or local tools. No paid provider is required by the core project.

## Quick start

```bash
git clone https://github.com/LGustavos/the-unanswered-ledger.git
cd the-unanswered-ledger
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e .
python -m ledger init-episode 001-flannan-isles
```

Open the repository in Claude Code. Suggested first session:

1. `/ledger:research 001-flannan-isles`
2. Review and complete `episodes/001-flannan-isles/research/`.
3. `/ledger:write 001-flannan-isles`
4. `/ledger:review 001-flannan-isles`
5. Create narration and visual assets; fill `production/timeline.json`.
6. `/ledger:render 001-flannan-isles`

Commands are also documented in `docs/WORKFLOW.md`.

## Project commands

- `/ledger:new-episode <slug>`
- `/ledger:research <slug>`
- `/ledger:write <slug>`
- `/ledger:review <slug>`
- `/ledger:render <slug>`
- `/ledger:package <slug>`

## CLI

```bash
python -m ledger init-episode 001-flannan-isles
python -m ledger check episodes/001-flannan-isles
python -m ledger render episodes/001-flannan-isles
```

## Episode structure

```
episodes/<slug>/
  brief.md
  research/
    sources.md
    claims.csv
    research-notes.md
  script/
    outline.md
    narration.md
  production/
    shot-list.csv
    timeline.example.json
    timeline.json
    audio/
    visuals/
  publishing/
    metadata.md
    review-checklist.md
  output/
```

## Production principles

1. Every material factual claim must map to a credible source.
2. Distinguish documented fact, reasonable inference, disputed account, and speculation.
3. Never invent quotations, logbooks, witness statements, archival records, or source URLs.
4. AI-generated reconstructions must not be presented as genuine archival footage or photographs.
5. Record licenses and attribution for third-party assets.
6. Avoid sensationalizing victims or presenting unsupported paranormal explanations as fact.
7. Do not clone a living person's voice without explicit permission.
8. Do not publish automatically. Human approval is mandatory.

See [Editorial Policy](config/editorial-policy.md), [Workflow](docs/WORKFLOW.md), and [Installation](docs/INSTALLATION.md).
