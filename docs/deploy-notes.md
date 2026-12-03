# Deploy Notes

## Host
This is the CloudByte ops reporter host (Amazon Linux 2023 EC2 instance).

## How to connect
From a terminal:

ssh -i ~/.ssh/cloudbyte-ops.pem ec2-user@<IP>

The real IP is in the instructor’s message (not stored in this repository).

## Key file
The key is kept at ~/.ssh/cloudbyte-ops.pem on the machine used to connect.

## Python Versions
The host runs Python 3.9.25 and my laptop runs 3.14.6.

## Interpreter
The job runs with the full path `/usr/bin/python3`.
Nothing extra needs to be installed; the standard library is enough.

## The host's clock
The host’s clock is UTC, but the scheduled job uses CRON_TZ=Europe/Berlin.
So the job runs at 07:00 Europe/Berlin time every morning, not UTC. 

Example from the same moment:  
- Host: Thu Dec  3 09:43:52 UTC 2026  
- Laptop: Thu Dec  3 10:51:46 WEST 2026  

## Files on the host
All three files live in one folder on the host:

- `/home/ec2-user/ops/cloudbyte_report.py`
- `/home/ec2-user/ops/cloudbyte_access.log`
- `/home/ec2-user/ops/users.csv`

I ran the reporter from that folder and the report matched the laptop baseline.

## Scheduled job
- Report goes to `/home/ec2-user/report.txt`
- Log messages go to `/home/ec2-user/cron-report.err`
- Runs at 7:00 every morning in Europe/Berlin time

## Checking a scheduled run
After the job has run, check the two files:

head -1 /home/ec2-user/report.txt
# should start with: CloudByte Access Report

wc -l /home/ec2-user/report.txt
# should be 118 lines

cat /home/ec2-user/cron-report.err
# should show only the two INFO lines (loaded records + no --user given)