# Part D: Reports and Data Management
import csv
import json
from data import incidents, teams, assignments
import part_c

FIELDS = ["id", "type", "location", "date", "time", "description", "severity", "status"]


def save():
    with open("incidents.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(incidents.values())
    with open("assignments.json", "w") as file:
        json.dump({"teams": teams, "assignments": assignments}, file, indent=4)
    return "Records saved."


def load():
    try:
        with open("incidents.csv", newline="") as file:
            for row in csv.DictReader(file):
                incidents[row["id"]] = dict(row)
        with open("assignments.json") as file:
            saved = json.load(file)
        teams.update(saved["teams"])
        assignments.clear()
        assignments.extend(saved["assignments"])
    except FileNotFoundError:
        return "No previous records found."
    return "Records loaded."


def write_report(filename, text):
    with open(filename, "w") as file:
        file.write(text)
    return f"{text}\n\nSaved to {filename}"


def area_report():
    areas = {}
    for i in incidents.values():
        areas.setdefault(i["location"], []).append(f"  {i['id']} {i['type']} ({i['status']})")
    text = "AREA-WISE INCIDENT REPORT\n"
    for area, lines in areas.items():
        text += f"\n{area}: {len(lines)}\n" + "\n".join(lines) + "\n"
    return write_report("area_report.txt", text)


def performance_report():
    text = "\n".join(["RESPONSE PERFORMANCE REPORT", part_c.total(),
                      part_c.average_time(), part_c.resolution_percentage(),
                      "Most active team: " + part_c.active_team()])
    return write_report("performance_report.txt", text)
