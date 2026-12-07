# CLAUDE.md

Rules for working on the CloudByte Ops Reporter. Host details are in `docs/deploy-notes.md`.

## Git workflow
- Work only on the `ai-experiments` branch. Never commit to, merge into or push `main`.
- Don't make commits. I review the diff and commit myself, with an `Assisted-by: LLM Claude Code` trailer.
- Never edit, stage or commit `baseline-report.txt`. It is my local, untracked reference run.

## Checking a change
- After any change, the report must still match the baseline exactly:
  ```bash
  python cloudbyte_report.py > after.txt && diff baseline-report.txt after.txt
  ```
  No output means the report is unchanged. Delete `after.txt` afterwards.
- On this Windows laptop use `python` (the venv), not `python3`, which runs a different Python.
- If a change is meant to alter the report, say so before making it. Deploy checks depend on the current output.

## Constraints
- Standard library only. The host has no extra packages installed.
- The host runs Python 3.9 (my laptop runs 3.14). Don't use features newer than 3.9, such as `match` statements or `X | Y` type unions.
- Never connect to the host (no `ssh` or `scp`).

## Conventions
- When a feature lands, add one line describing it to `README.md`.