# Linux health auditor
Read-only local diagnostics for memory use, filesystem capacity and one-minute load average. Designed for Linux lab machines; no sudo or network connection.
## Run
```bash
python3 health.py --filesystem / --warning 80 --critical 90
python3 -m unittest discover -s tests -v
```
The tool reads `/proc/meminfo`, `/proc/loadavg` and filesystem usage, writes JSON to stdout and never changes the system. Load average is informational, not a CPU utilisation percentage. Exit 0: OK; 1: warning; 3: critical; 2: invalid input or unavailable data.
## Example
```json
{"metrics":{"memory_percent":42.5,"disk_percent":38.2,"load_1m":0.25},"status":{"memory_percent":"ok","disk_percent":"ok"},"severity":"ok"}
```
Example values are synthetic. Thresholds are illustrative; validate them against actual service requirements. This is not comprehensive monitoring or a security compliance scan.

See the [triage guide](docs/triage.md) for metric interpretation, exit codes and safe lab follow-up.
