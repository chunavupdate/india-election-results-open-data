#!/usr/bin/env python3
"""Summarize 2022 narrow-margin (<1,000 votes) seats ahead of 2027 state elections."""

import csv
from collections import defaultdict
from pathlib import Path

TABLES_DIR = Path(__file__).resolve().parent.parent / "tables"


def load_csv(filename: str) -> list[dict[str, str]]:
    with (TABLES_DIR / filename).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def main() -> None:
    summary = load_csv("2027_upcoming_states_summary.csv")
    narrow = load_csv("2022_narrow_margin_seats_under_1000.csv")

    by_state: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in narrow:
        by_state[row["state"]].append(row)

    print("2027 Upcoming State Elections — 2022 Battleground Summary (<1,000 Vote Margin)")
    print("=" * 78)
    for st in summary:
        name = st["state"]
        seats = st["total_seats"]
        turnout = f"{st['statewide_turnout_pct']}%" if st["statewide_turnout_pct"] else "N/A"
        tight = st["seats_margin_under_1000"] or "N/A (party-level only)"
        print(f"\n{name} ({st['last_assembly_year']}): {seats} seats | Turnout: {turnout} | <1,000-vote seats: {tight}")
        for seat in by_state.get(name, [])[:3]:
            print(
                f"  - {seat['constituency']}: {seat['winner']} ({seat['winner_party']}) "
                f"def. {seat['runner_up']} ({seat['runner_up_party']}) by {seat['margin_votes']} votes"
            )

    print("\n" + "=" * 78)
    print(f"Total verified <1,000-vote seats across 6 full-candidate 2022 datasets: {len(narrow)}")
    print("Source: Official ECI/SEC records compiled by ChunavUpdate.com (CC BY 4.0)")
    print("Open Data Hub: https://chunavupdate.com/en/open-data/")
    print("Zenodo DOI:    https://doi.org/10.5281/zenodo.25494139")


if __name__ == "__main__":
    main()
