#!/usr/bin/env python3
"""Summarise a day of CloudByte's access log for the operations team."""
import csv
import re
import argparse
import logging

logging.basicConfig(
    level=logging.WARNING,
    format="%(levelname)s: %(message)s",
)
logger = logging.getLogger(__name__)

LOG_LINE = r'(?P<date>\d{4}-\d{2}-\d{2})T(?P<time>\d{2}:\d{2}:\d{2}) (?P<user>[a-z]+) (?P<action>[a-z]+) "(?P<path>[^"]+)" (?P<status>\d+)'

def get_user(record):
    """Return the username from a log record."""
    return record["user"]

def get_hour(record):
    """Return the hour (first two characters of the time) from a log record."""
    return record["time"][:2]

def by_count_then_name(pair):
    """Sort key: busiest first, ties broken A-to-Z by name."""
    count, name = pair
    return (-count, name)

def count_and_rank(records, get_key):
    """Count occurrences of a key and return them ranked busiest first."""
    counts = {}
    for record in records:
        key = get_key(record)
        counts[key] = counts.get(key, 0) + 1

    pairs = [(count, key) for key, count in counts.items()]
    pairs.sort(key=by_count_then_name)
    return pairs

def get_action(record):
    """Return the action from a log record."""
    return record["action"]

def get_path(record):
    """Return the path from a log record."""
    return record["path"]

def main():
    """Parse arguments, read the log and roster, and print the full report."""
    parser = argparse.ArgumentParser(
        description="Summarise a day of CloudByte's access log for the operations team."
    )
    parser.add_argument(
        "log",
        nargs="?",
        default="cloudbyte_access.log",
        help="path to the access log (default: cloudbyte_access.log)",
    )
    parser.add_argument(
        "--roster",
        default="users.csv",
        help="path to the staff roster CSV (default: users.csv)",
    )
    parser.add_argument(
        "--user",
        help="user to show the detailed activity block for",
    )
    parser.add_argument(
        "-v",
        action="store_true",
        help="show extra detail (INFO messages)",
    )
    args = parser.parse_args()

    if args.v:
        logger.setLevel(logging.INFO)

    # Read the log, skipping malformed lines
    records = []
    with open(args.log) as f:
        for lineno, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            m = re.fullmatch(LOG_LINE, line)
            if m is None:
                logger.warning("skipping malformed line %d", lineno)
                continue
            records.append(m.groupdict())

    logger.info("loaded %d records from %s", len(records), args.log)
    if args.user is None:
        logger.info("no --user given; skipping the per-user report")

    first = f"{records[0]['date']} {records[0]['time']}"
    last = f"{records[-1]['date']} {records[-1]['time']}"

    print("CloudByte Access Report")
    print(f"{len(records)} events from {first} to {last}")

    # Read the staff roster into a {username: department} lookup.
    with open(args.roster) as f:
        dept_of = {row["username"]: row["department"] for row in csv.DictReader(f)}

    def get_department(record):
        """Return the department for the user in a log record."""
        return dept_of.get(record["user"], "Unknown")

    print()   # blank line

    for record in records:
        print(f"{record['date']} {record['time']}  {record['user']}  {record['action']}")

    print()  # blank line

    user_pairs = count_and_rank(records, get_user)

    print("Most active users")
    for rank, (count, name) in enumerate(user_pairs, start=1):
        print(f"  {rank}. {name}: {count} events")

    print()
    print("Busiest hours")
    hour_pairs = count_and_rank(records, get_hour)
    for count, hour in hour_pairs:
        print(f"  {hour}:00  {count} events")

    print()
    print("Activity by type")
    action_pairs = count_and_rank(records, get_action)
    for rank, (count, action) in enumerate(action_pairs, start=1):
        print(f"  {rank}. {action}: {count} events")

    print()
    print("Most active logins")
    login_records = [record for record in records if get_action(record) == "login"]
    for rank, (count, user) in enumerate(count_and_rank(login_records, get_user), 1):
        print(f"  {rank}. {user}: {count} events")

    # Per-user block only when --user is given
    if args.user is not None:
        print()
        print(f"Activity for {args.user}")
        person_records = [record for record in records if get_user(record) == args.user]
        for rank, (count, action) in enumerate(count_and_rank(person_records, get_action), 1):
            print(f"  {rank}. {action}: {count} events")

    # Activity by department
    print()
    print("Activity by department")
    dept_counts = {}
    for record in records:
        user = get_user(record)
        dept = dept_of[user]
        dept_counts[dept] = dept_counts.get(dept, 0) + 1
    for i, (dept, count) in enumerate(sorted(dept_counts.items(), key=lambda x: (-x[1], x[0])), 1):
        print(f"  {i}. {dept}: {count} events")

    print()
    print("Most requested paths")
    path_pairs = count_and_rank(records, get_path)
    for i, (count, path) in enumerate(path_pairs, 1):
        print(f"  {i}. {path}: {count} requests")

    print()
    print("Failed requests by department")
    failures = [r for r in records if r["status"] != "200"]
    dept_pairs = count_and_rank(failures, get_department)
    for i, (count, dept) in enumerate(dept_pairs, 1):
        print(f"  {i}. {dept}: {count} failed")

    print()
    print("Failed requests by path")
    path_pairs = count_and_rank(failures, get_path)
    for i, (count, path) in enumerate(path_pairs, 1):
        print(f"  {i}. {path}: {count} failed")

if __name__ == "__main__":
    main()