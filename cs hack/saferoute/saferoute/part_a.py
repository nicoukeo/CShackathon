# Part A: Incident Management
from data import incidents, show, SEVERITY


def register(iid, itype, location, date, time, description, severity):
    iid, severity = iid.upper(), severity.title()
    if not all([iid, itype, location, date, time, description]):
        return "All fields are required."
    if iid in incidents:
        return "Incident ID already exists."
    if severity not in SEVERITY:
        return "Severity must be Low, Medium, High or Critical."
    incidents[iid] = {"id": iid, "type": itype.title(), "location": location.title(),
                      "date": date, "time": time, "description": description,
                      "severity": severity, "status": "Open"}
    return "Incident registered."


def display():
    return show(incidents.values())


def search(word):
    word = word.lower()
    return show([i for i in incidents.values()
                 if word in (i["id"].lower(), i["type"].lower())])


def update(iid, field, value):
    iid, field = iid.upper(), field.lower()
    if iid not in incidents:
        return "Incident not found."
    if field not in ["type", "location", "date", "time", "description", "severity"]:
        return "This field cannot be updated."
    if field in ["type", "location", "severity"]:
        value = value.title()
    if not value or (field == "severity" and value not in SEVERITY):
        return "Invalid value."
    incidents[iid][field] = value
    return "Incident updated."


def by_severity():
    result = ""
    for level in reversed(SEVERITY):
        group = [i for i in incidents.values() if i["severity"] == level]
        result += f"--- {level} ---\n{show(group)}\n"
    return result


def unresolved():
    return show([i for i in incidents.values() if i["status"] != "Resolved"])
