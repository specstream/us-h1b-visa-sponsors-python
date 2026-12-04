#!/usr/bin/env python3
"""Filter the 5,000 US H-1B sponsoring employers by state, occupation, wage and wage level.

Data: data/us_h1b_sponsors_wage_data_2026.csv (CC BY 4.0, SpecStream SAS). Standard library only.
"""
import argparse
import csv
from pathlib import Path

DATA = Path(__file__).parent / "data" / "us_h1b_sponsors_wage_data_2026.csv"
NUMERIC = ("certified_h1b_cases", "certified_perm_cases", "positions_requested", "median_offered_wage_usd",
           "top_h1b_role_cases", "top_h1b_role_median_offered_wage_usd", "top_h1b_role_median_prevailing_wage_usd")


def load(path=DATA):
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            for col in NUMERIC:
                row[col] = int(row[col]) if row[col] else None
            yield row


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--state", help="employer state, such as TX")
    p.add_argument("--worksite-state", help="state of the largest H-1B role's worksite")
    p.add_argument("--occupation", help="text in the SOC occupation, such as 'Data Scientists' or 15-2051")
    p.add_argument("--title", help="text in the job title, such as 'Engineer'")
    p.add_argument("--min-wage", type=int, default=0, help="lowest median offered wage of the largest role, in US dollars")
    p.add_argument("--level", choices=["I", "II", "III", "IV"], help="Department of Labor wage level of the largest role")
    p.add_argument("--min-cases", type=int, default=0, help="fewest certified H-1B cases")
    p.add_argument("--sort", choices=["cases", "wage"], default="cases")
    p.add_argument("--top", type=int, default=20)
    a = p.parse_args()

    rows = []
    for r in load():
        wage = r["top_h1b_role_median_offered_wage_usd"] or 0
        if a.state and r["state"] != a.state.upper():
            continue
        if a.worksite_state and r["top_h1b_worksite_state"] != a.worksite_state.upper():
            continue
        if a.occupation and a.occupation.lower() not in r["top_h1b_occupation_soc"].lower():
            continue
        if a.title and a.title.lower() not in r["top_h1b_job_title"].lower():
            continue
        if wage < a.min_wage or r["certified_h1b_cases"] < a.min_cases:
            continue
        if a.level and r["top_h1b_role_wage_level"] != a.level:
            continue
        rows.append(r)
    key = "certified_h1b_cases" if a.sort == "cases" else "top_h1b_role_median_offered_wage_usd"
    rows.sort(key=lambda r: -(r[key] or 0))
    print(f"{len(rows):,} employers match\n")
    for r in rows[: a.top]:
        offered = r["top_h1b_role_median_offered_wage_usd"]
        prevailing = r["top_h1b_role_median_prevailing_wage_usd"]
        print(f"{r['employer']} ({r['city']}, {r['state']}): {r['certified_h1b_cases']:,} H-1B cases")
        print(f"  largest role: {r['top_h1b_job_title']} | {r['top_h1b_occupation_soc']} | level {r['top_h1b_role_wage_level'] or 'not given'}")
        print(f"  offered ${offered or 0:,} vs prevailing ${prevailing or 0:,} | {r['specstream_employer_url']}")


if __name__ == "__main__":
    main()
