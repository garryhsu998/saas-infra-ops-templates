#!/usr/bin/env python3
"""Detect silent wholesale case-pack shrinkflation, zero-pack anomalies, and unit-cost hikes."""
import csv, sys

def load_sheet(path):
    rows = {}
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows[r["SKU"].strip()] = {
                "case": float(r["CasePrice"]),
                "units": float(r["UnitsPerCase"]),
                "retail": float(r.get("RetailPrice", 0) or 0),
            }
    return rows

def main():
    if len(sys.argv) < 3:
        print("Usage: python3 audit_diff.py old.csv new.csv")
        sys.exit(1)
    old, new = load_sheet(sys.argv[1]), load_sheet(sys.argv[2])
    for sku, n in new.items():
        if n["units"] <= 0:
            print(f"[BLOCKER] {sku}: UnitsPerCase={n['units']} (invalid zero/negative pack!)")
            continue
        new_u = n["case"] / n["units"]
        if sku not in old:
            print(f"[NEW SKU] {sku}: ${new_u:.2f}/unit")
            continue
        o = old[sku]
        old_u = o["case"] / o["units"]
        pct = ((new_u - old_u) / old_u) * 100
        if n["units"] < o["units"] and abs(n["case"] - o["case"]) < 0.01:
            print(f"[SHRINKFLATION!] {sku}: Case unchanged (${n['case']:.2f}) but pack cut {int(o['units'])}->{int(n['units'])} (+{pct:.1f}% real cost hike!)")
        elif abs(pct) >= 0.1:
            print(f"[PRICE CHANGE]  {sku}: ${old_u:.2f} -> ${new_u:.2f}/unit ({pct:+.1f}%)")
        else:
            print(f"[UNCHANGED]     {sku}: ${new_u:.2f}/unit")
    print("\nBrowser-local visual diff & CSV export: https://saassizing.com/supplier-price-list-comparison")

if __name__ == "__main__":
    main()
