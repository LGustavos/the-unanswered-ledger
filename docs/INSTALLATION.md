# Installation

Requirements: Claude Code, Python 3.11+, Git. FFmpeg is required only for rendering.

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

Claude Code reads root `CLAUDE.md` and project-level `.claude/` agents, commands, and skills. Review tool permissions before use; do not enable broad permissions for convenience.

Smoke test:
```bash
ledger init-episode 001-smoke-test
ledger check episodes/001-smoke-test
```

No external service/API is required for the core CLI. Research and media providers are optional and must be configured separately. See README and docs/WORKFLOW.md.
