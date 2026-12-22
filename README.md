# project-09: Date & Time

Date arithmetic, countdowns, and schedule calculations.

Three complete, standalone Python 3 applications. Standard library only — no dependencies to install.

| Application | What it does | Run |
| --- | --- | --- |
| [date_calculator](date_calculator/) | Add or subtract days from a date and compute the difference between two dates. | `cd date_calculator && python3 date_calculator.py --help` |
| [countdown_timer](countdown_timer/) | Break the time until a target date into days, hours, minutes, and seconds. | `cd countdown_timer && python3 countdown_timer.py --help` |
| [schedule_planner](schedule_planner/) | Find available meeting slots inside working hours given a list of busy intervals. | `cd schedule_planner && python3 schedule_planner.py --help` |

## Test everything in this repo

```sh
for d in */; do (cd "$d" && python3 -m unittest discover -p 'test_*.py'); done
```
