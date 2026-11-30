# Task Tracker - Assignment #05

Small offline Python 3.10+ task tracker. No third-party packages, network calls, accounts or secrets.

## Architecture
- `cli.py`: argparse CLI entry point
- `tracker.py`: add/list/complete/delete and local JSON storage
- `tests/test_tracker.py`: unittest regression tests
- `AGENTS.md`: allowed/prohibited actions for coding assistants

## Setup
`python --version` (Python 3.10+). No installation needed.

## Commands
- `python cli.py --file tasks.json add "Study for SE"`
- `python cli.py --file tasks.json list`
- `python cli.py --file tasks.json complete 1`
- `python cli.py --file tasks.json delete 1`
- `python -m unittest discover -s tests -v`
- `python -m compileall -q cli.py tracker.py tests`

## Limitations
Only local, single-user use is supported. A corrupt JSON file raises an error. No concurrent writes, encryption, automatic backups, or complete JSON schema validation. Keep backups of important task data; do not store sensitive data.

## Release
CONDITIONAL for non-sensitive, single-user local use; review the risk register before broader use.
## Assignment 6 — Low-code Prototype

[Open Task Tracker in Appsmith](https://app.appsmith.com/app/my-first-application/page1-6b0dbbb05e0df5cfae4d8a1b)

The Appsmith prototype stores tasks separately from the Python CLI.
