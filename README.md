# CloudByte Ops Reporter
A command-line tool that summarises CloudByte Solutions' operational activity.
Built across the Python chapter of the cloud bootcamp, one feature per section.

## Running it
It now ranks users by how active they are, listing the most active first.

It now ranks three views, most active users, busiest hours, and activity by type, all through one shared function.

It now filters as well as ranks, with a login-activity view and a per-user breakdown built from list comprehensions.

It now reads the staff roster from users.csv and joins it to the log to report activity by department.

## Section 7: Regex Parsing
Parses the upgraded log with a regular expression and adds reports for most requested paths and failed requests (by department and by path).

It now runs from the command line: give it a log path to read, `--user NAME` for one person's breakdown, and `-v` for extra detail. A line it can't read is skipped and logged instead of stopping the run.

## Where the reporter runs
The reporter now runs unattended on the CloudByte ops host every morning.
See `docs/deploy-notes.md` for the host, paths, schedule, and how to check a run.