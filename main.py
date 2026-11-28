#!/usr/bin/env python3
"""Read battery metadata from Linux sysfs and produce a compact report."""
import argparse, json, sys
from pathlib import Path

ROOT=Path("/sys/class/power_supply")
def read_number(path):
    try: return int(path.read_text().strip())
    except (OSError,ValueError): return None

def battery_report(root=ROOT):
    reports=[]
    if not root.exists(): return reports
    for d in sorted(root.iterdir()):
        try: kind=(d/"type").read_text().strip()
        except OSError: continue
        if kind.lower()!="battery": continue
        design=read_number(d/"energy_full_design") or read_number(d/"charge_full_design")
        full=read_number(d/"energy_full") or read_number(d/"charge_full")
        now=read_number(d/"energy_now") or read_number(d/"charge_now")
        cycles=read_number(d/"cycle_count")
        unit="uWh" if (d/"energy_full").exists() else "uAh"
        health=round(full/design*100,1) if design and full and design>0 else None
        reports.append({"name":d.name,"manufacturer":safe_text(d/"manufacturer"),
          "model":safe_text(d/"model_name"),"status":safe_text(d/"status"),
          "capacity_percent":read_number(d/"capacity"),"energy_or_charge_unit":unit,
          "design_capacity":design,"full_capacity":full,"current":now,
          "estimated_health_percent":health,"cycle_count":cycles})
    return reports

def safe_text(path):
    try: return path.read_text().strip() or None
    except OSError: return None

def self_test():
    assert health_percent(50,100)==50.0
    assert health_percent(None,100) is None
    assert health_percent(120,100)==120.0
    print("Self-test passed.")

def health_percent(full,design):
    return round(full/design*100,1) if full is not None and design and design>0 else None

def main():
    p=argparse.ArgumentParser(description="Read-only Linux battery health report")
    p.add_argument("--json",action="store_true"); p.add_argument("--root",type=Path,default=ROOT)
    p.add_argument("--self-test",action="store_true"); a=p.parse_args()
    if a.self_test: self_test(); return 0
    rows=battery_report(a.root)
    if a.json: print(json.dumps(rows,indent=2))
    elif not rows: print("No battery devices found in",a.root)
    else:
        for b in rows:
            print(f'{b["name"]}: {b["status"] or "unknown"} · capacity {b["capacity_percent"] if b["capacity_percent"] is not None else "?"}% · health {b["estimated_health_percent"] if b["estimated_health_percent"] is not None else "?"}% · cycles {b["cycle_count"] if b["cycle_count"] is not None else "?"}')
    return 0
if __name__=="__main__": raise SystemExit(main())
