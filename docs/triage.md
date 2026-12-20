# Linux health triage
This tool reports a point-in-time snapshot, not historical monitoring.
- Memory pressure: inspect available memory and then investigate with free, vmstat and process metrics on an authorized lab host.
- Disk pressure: inspect the affected filesystem and investigate growth; do not delete files automatically.
- Load: compare load with available CPU capacity and check whether workload is CPU- or IO-bound.
Use controlled fixtures with --proc to exercise malformed input. The actual filesystem metric still comes from --filesystem. The threshold exit codes are 0 (ok), 1 (warning), 3 (critical); argparse errors use 2.
