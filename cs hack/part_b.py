# Part B: Emergency Team Management
from data import incidents, teams, assignments, show


def add_team(tid, name, specialization, available):
    tid, available = tid.upper(), available.title()
    if not all([tid, name, specialization]):
        return "All fields are required."
    if tid in teams:
        return "Team ID already exists."
    if available not in ["Yes", "No"]:
        return "Availability must be Yes or No."
    teams[tid] = {"id": tid, "name": name, "specialization": specialization.title(),
                  "available": available}
    return "Team registered."


def display_teams():
    return show(teams.values())


def check(tid):
    tid = tid.upper()
    if tid not in teams:
        return "Team not found."
    return "Available" if teams[tid]["available"] == "Yes" else "Not available"


def assign(iid, tid):
    iid, tid = iid.upper(), tid.upper()
    if iid not in incidents or tid not in teams:
        return "Invalid incident ID or team ID."
    if incidents[iid]["status"] != "Open":
        return "Incident is not open."
    if teams[tid]["available"] != "Yes":
        return "Team is not available."
    teams[tid]["available"] = "No"
    incidents[iid]["status"] = "Assigned"
    assignments.append({"incident_id": iid, "team_id": tid, "minutes": None})
    return "Team assigned."


def update_status(iid, status):
    iid, status = iid.upper(), status.title()
    if iid not in incidents or incidents[iid]["status"] in ["Open", "Resolved"]:
        return "No active response for this incident."
    if status not in ["En Route", "On Site"]:
        return "Status must be En Route or On Site."
    incidents[iid]["status"] = status
    return "Status updated."


def resolve(iid, minutes):
    iid = iid.upper()
    try:
        minutes = int(minutes)
    except ValueError:
        return "Minutes must be a whole number."
    if minutes < 0:
        return "Minutes cannot be negative."
    for a in assignments:
        if a["incident_id"] == iid and a["minutes"] is None:
            a["minutes"] = minutes
            teams[a["team_id"]]["available"] = "Yes"
            incidents[iid]["status"] = "Resolved"
            return "Incident resolved."
    return "No active response for this incident."
