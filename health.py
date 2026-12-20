"""Read-only local Linux health assessment. No elevated privileges required."""
import argparse, json, shutil, math
from pathlib import Path

def parse_meminfo(text):
    values={}
    for line in text.splitlines():
        if ":" in line:
            key,raw=line.split(":",1)
            parts=raw.split()
            if parts and parts[0].isdigit():
                values[key]=int(parts[0])
    total=values.get("MemTotal",0)
    avail=values.get("MemAvailable")
    if total<=0 or avail is None or not 0<=avail<=total:
        raise ValueError("missing or invalid MemTotal/MemAvailable")
    return round((total-avail)*100/total,2)

def classify(percent, warning=80, critical=90):
    if not 0<=percent<=100 or not 0<=warning<critical<=100:
        raise ValueError("invalid percentages or thresholds")
    return "critical" if percent>=critical else "warning" if percent>=warning else "ok"

def snapshot(proc=Path("/proc"), filesystem=Path("/"),warning=80,critical=90):
    memory=parse_meminfo((proc/"meminfo").read_text())
    load=float((proc/"loadavg").read_text().split()[0])
    if not math.isfinite(load) or load<0:
        raise ValueError("invalid load average")
    disk=shutil.disk_usage(filesystem)
    disk_pct=round(100*disk.used/disk.total,2)
    metrics={"memory_percent":memory,"disk_percent":disk_pct,"load_1m":load}
    status={k:classify(v,warning,critical) for k,v in metrics.items() if k.endswith("_percent")}
    severity=max(status.values(),key=["ok","warning","critical"].index)
    return {"metrics":metrics,"status":status,"severity":severity}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--proc",type=Path,default=Path("/proc"),help="Alternate proc data directory for reproducible lab tests")
    p.add_argument("--filesystem",type=Path,default=Path("/"))
    p.add_argument("--warning",type=float,default=80)
    p.add_argument("--critical",type=float,default=90)
    a=p.parse_args()
    try: report=snapshot(proc=a.proc,filesystem=a.filesystem,warning=a.warning,critical=a.critical)
    except (OSError,ValueError,ZeroDivisionError) as exc: p.error(str(exc))
    print(json.dumps(report,indent=2))
    return {"ok":0,"warning":1,"critical":3}[report["severity"]]

if __name__=="__main__": raise SystemExit(main())
