# The Unanswered Ledger

Evidence-led documentary production toolkit for **THE UNANSWERED LEDGER**. Built for Claude Code, Python 3.11+, and FFmpeg.

**REAL MYSTERIES. EVIDENCE. QUESTIONS THAT REMAIN.**

## Included
- 8 specialist Claude Code agents: researcher, fact-checker, story editor, scriptwriter, visual producer, audio producer, video editor, publisher.
- 6 project slash commands: `/new-episode`, `/research`, `/write`, `/review`, `/render`, `/package`.
- 4 reusable skills covering research, writing, visual rights, and YouTube packaging.
- Python CLI for episode scaffolding, structural validation, and basic FFmpeg still-image assembly.
- Source register, claim ledger, rights tracking, and mandatory human approval gates.

This is an assistant for creating documentary videos, not an autonomous publisher. No upload or publication is performed.

## Install

```bash
git clone https://github.com/LGustavos/the-unanswered-ledger.git
cd the-unanswered-ledger
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
.venv\Scripts\Activate.ps1
python -m pip install -e .
claude
```

Requirements: Claude Code, Python 3.11+, Git. FFmpeg is needed only to render. Core Python package has no external dependencies.

## First test

```bash
ledger init-episode 001-flannan-isles
ledger check episodes/001-flannan-isles
```

Then in Claude Code:
1. `/research 001-flannan-isles`
2. Review sources and claim ledger.
3. `/write 001-flannan-isles`
4. `/review 001-flannan-isles`
5. Create narration and visuals; copy `timeline.example.json` to `timeline.json`.
6. `/render 001-flannan-isles`

## Commands
- `/new-episode <slug>` — create workspace.
- `/research <slug>` — research and claim ledger.
- `/write <slug>` — outline and narration.
- `/review <slug>` — factual/editorial/rights audit.
- `/render <slug>` — local FFmpeg render.
- `/package <slug>` — YouTube metadata and thumbnail brief.

## CLI
```bash
ledger init-episode <slug>
ledger check episodes/<slug>
ledger render episodes/<slug>
```

## Editorial safeguards
Every material claim must map to a credible source. Separate fact, inference, disputed accounts, and speculation. Never invent quotations, documents, witness statements, or URLs. AI reconstructions must not be presented as authentic archival media. Track licenses and attribution. Review the full export and obtain human approval before publication.

See [Installation](docs/INSTALLATION.md), [Workflow](docs/WORKFLOW.md), and [Editorial Policy](config/editorial-policy.md).
