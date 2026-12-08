# CloudByte Ops Reporter

This is a course project. CloudByte is a made-up company, and the access log and staff roster are invented sample data.

The reporter reads a day of CloudByte's access log and the staff roster, and prints a plain-text report for the operations team. The report lists every event, then ranks the most active users, the busiest hours, activity by type, logins, activity by department and the most requested paths. It also counts requests whose status isn't 200, by department and by path.

## How to run it

It was run on Python 3.14.6 on a laptop and on Python 3.9.25 on the server. It uses only Python's standard library, so there is nothing to install.

Run it from the repo folder. Its default input files, `cloudbyte_access.log` and `users.csv`, are found relative to the folder you run it in, so from any other folder it stops with `FileNotFoundError`.

```bash
python cloudbyte_report.py
python cloudbyte_report.py --user alice
python cloudbyte_report.py --user bob -v
python cloudbyte_report.py cloudbyte_access.log --roster users.csv
```

Run `python cloudbyte_report.py --help` to see every option.

## Sample output

These lines came from a scheduled run on a server:

```text
CloudByte Access Report
45 events from 2026-06-15 08:42:13 to 2026-06-15 17:58:02

2026-06-15 08:42:13  alice  login
2026-06-15 08:45:01  bob  login
2026-06-15 08:51:30  carol  login
```

## Deployment

The reporter ran unattended on a server every morning, from a cron schedule. The server has since been deleted. See `docs/deploy-notes.md` for the paths and schedule that were used.

## Files

- `cloudbyte_report.py` is the reporter itself.
- `cloudbyte_access.log` is the sample access log it reads by default.
- `users.csv` is the sample staff roster that maps each username to a department.
