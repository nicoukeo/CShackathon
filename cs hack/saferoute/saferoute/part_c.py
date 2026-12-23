# Part C: Emergency Analytics
from data import incidents, teams, assignments


def count(values):
    """Count how many times each value appears."""
    result = {}
    for value in values:
        result[value] = result.get(value, 0) + 1
    return result


def top_types():
    counts = count([i["type"] for i in incidents.values()])
    top = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)[:3]
    return "\n".join(f"{name}: {n}" for name, n in top) or "No incidents yet."


def total():
    return f"Total incidents: {len(incidents)}"


def busiest_areas():
    counts = count([i["location"] for i in incidents.values()])
    if not counts:
        return "No incidents yet."
    highest = max(counts.values())
    areas = [area for area, n in counts.items() if n == highest]
    return f"{', '.join(areas)} ({highest} incidents)"


def average_time():
    times = [a["minutes"] for a in assignments if a["minutes"] is not None]
    if not times:
        return "No resolved incidents yet."
    return f"Average response time: {sum(times) / len(times):.1f} minutes"


def active_team():
    counts = count([a["team_id"] for a in assignments])
    if not counts:
        return "No assignments yet."
    highest = max(counts.values())
    names = [teams[tid]["name"] for tid, n in counts.items() if n == highest]
    return f"{', '.join(names)} ({highest} assignments)"


def resolution_percentage():
    if not incidents:
        return "No incidents yet."
    done = len([i for i in incidents.values() if i["status"] == "Resolved"])
    return f"Resolved: {done / len(incidents) * 100:.1f}%"
