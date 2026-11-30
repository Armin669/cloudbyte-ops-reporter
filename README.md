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