# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

CloudByte Ops Reporter is a single-file command-line tool (`cloudbyte_report.py`) that summarises a day of CloudByte's access log for the operations team. It is a cloud bootcamp course project: features are added one per course section. The README records each section's addition, so add a line there when a new feature lands.

## Commands

Use only the standard library. `requirements.txt` is deliberately empty, and the production host has nothing extra installed.

```bash
python cloudbyte_report.py                       # defaults: cloudbyte_access.log + users.csv
python cloudbyte_report.py path/to/log --roster users.csv --user alice -v
```

- `--user NAME` adds the per-user activity block.
- `-v` raises logging to INFO. Log messages go to stderr; the report goes to stdout.

There is no test suite or linter. To check for regressions, compare the output against `baseline-report.txt`, a known-good run with the default arguments:

```bash
python cloudbyte_report.py > /tmp/report.txt && diff baseline-report.txt /tmp/report.txt
```

## Architecture

- **Parsing:** Each log line must fully match the `LOG_LINE` regex (`<date>T<time> <user> <action> "<path>" <status>`). Each match becomes a dict through `groupdict()`, so every field, including `status`, is a string. Lines that don't match are skipped with a WARNING, not treated as fatal.
- **Ranking:** Most report sections go through `count_and_rank(records, get_key)`. It returns `(count, key)` pairs sorted busiest first, with ties broken alphabetically. Key functions are small `get_*` helpers. To add a view, filter `records` with a list comprehension and pass a key function to `count_and_rank`.
- **Roster join:** `users.csv` (`username,department`) is loaded into a `dept_of` dict. `get_department` falls back to `"Unknown"`, but the "Activity by department" section indexes `dept_of[user]` directly and hand-rolls its own sort. A log user who isn't in the roster would raise a KeyError there.
- **Output contract:** The report's section order and formatting are relied on downstream. Deploy checks expect the first line to be `CloudByte Access Report` and the report to be 118 lines long. A change to the output changes that contract, so update `baseline-report.txt` and `docs/deploy-notes.md` along with it.

## Deployment constraints

See `docs/deploy-notes.md`. The reporter runs unattended from cron at 07:00 Europe/Berlin on an Amazon Linux EC2 host:

- It runs under `/usr/bin/python3`, which is **Python 3.9**, while development happens on 3.14. Don't use syntax or stdlib features newer than 3.9, such as `match` statements or `X | Y` type unions at runtime.
- It runs from `/home/ec2-user/ops/`, with the log and roster alongside the script. The default relative paths depend on that working directory.
- Under cron, stderr should contain only the two INFO lines ("loaded N records", "no --user given"). Any new log message shows up in `cron-report.err`.
