"""CrewBalance: review weekly allocation data from CSV files (Python standard library only)."""
import csv
from pathlib import Path
from collections import defaultdict

BASE_DIR = Path(__file__).resolve().parent
ALLOCATION_FILE = BASE_DIR / "CrewBalance_Allocations.csv"
CAPACITY_FILE = BASE_DIR / "CrewBalance_Capacity.csv"
THRESHOLD = 1.0  # 100 percent of weekly capacity

def read_capacity(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return {r["Engineer ID"]: {"hours": int(r["Weekly Capacity Hours"]), "skill": r["Primary Skill"]}
                for r in csv.DictReader(f)}

def read_assignments(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["Planned Hours"] = int(r["Planned Hours"])
        r["Priority (1=highest)"] = int(r["Priority (1=highest)"])
    return rows

def analyze(assignments, capacity):
    loads = defaultdict(int)
    grouped = defaultdict(list)
    for r in assignments:
        engineer = r["Engineer ID"]
        if engineer not in capacity:
            raise ValueError(f"No capacity record for {engineer}")
        h = r["Planned Hours"]
        if h < 0 or h > 40:
            raise ValueError(f"Invalid weekly hours in {r['Assignment ID']}")
        key = (engineer, r["Week"])
        loads[key] += h
        grouped[key].append(r)
    result = []
    for (engineer, week), hours in sorted(loads.items()):
        cap = capacity[engineer]["hours"]
        item = {"engineer": engineer, "week": week, "hours": hours, "capacity": cap,
                "utilization": round(hours / cap * 100), "suggestion": None}
        if hours > cap * THRESHOLD:
            excess = hours - cap * THRESHOLD
            # Try lower-priority work first; priority 1 is the highest priority.
            candidate_rows = sorted(grouped[(engineer, week)],
                                    key=lambda r: (-r["Priority (1=highest)"], -r["Planned Hours"]))
            for task in candidate_rows:
                skill = task["Required Skill"]
                receivers = []
                for other, profile in capacity.items():
                    if other == engineer or profile["skill"] != skill:
                        continue
                    spare = profile["hours"] * THRESHOLD - loads[(other, week)]
                    if spare > 0:
                        receivers.append((spare, other))
                if receivers:
                    spare, other = sorted(receivers, reverse=True)[0]
                    move = int(min(excess, task["Planned Hours"], spare))
                    if move:
                        item["suggestion"] = {"move": move, "project": task["Project"], "to": other,
                                              "skill": skill, "spare": int(spare)}
                        break
            item["status"] = "OVER CAPACITY"
        else:
            item["status"] = "OK"
        result.append(item)
    return result

def print_report(rows):
    week = rows[0]["week"] if rows else "No data"
    print("CREWBALANCE | WEEKLY CAPACITY REVIEW")
    print(f"Week: {week} | Alert threshold: {int(THRESHOLD * 100)}% | Fictional sample data")
    print("-" * 78)
    print(f"{'ENGINEER':<12} {'LOAD':>9} {'UTIL.':>7}  {'STATUS':<16} SUGGESTION")
    print("-" * 78)
    for r in rows:
        s = r["suggestion"]
        suggestion = (f"Review moving {s['move']}h {s['project']} work to {s['to']}"
                      if s else "—")
        print(f"{r['engineer']:<12} {r['hours']:>3}/{r['capacity']:<5} "
              f"{r['utilization']:>5}%  {r['status']:<16} {suggestion}")
    print("-" * 78)
    print("MANAGER REVIEW: approve, edit, or reject. This prototype never changes the plan.")
    for r in rows:
        if r["suggestion"]:
            s = r["suggestion"]
            print(f"WHY: skill match = {s['skill']}; recipient has {s['spare']}h free.")
            break

if __name__ == "__main__":
    print_report(analyze(read_assignments(ALLOCATION_FILE), read_capacity(CAPACITY_FILE)))
