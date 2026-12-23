# One list of all features: (name, function, inputs needed)
import part_a
import part_b
import part_c
import part_d

ACTIONS = [
    ("Register incident", part_a.register,
     ["Incident ID", "Type", "Location", "Date", "Time", "Description", "Severity"]),
    ("Show all incidents", part_a.display, []),
    ("Search incidents", part_a.search, ["ID or type"]),
    ("Update incident", part_a.update, ["Incident ID", "Field", "New value"]),
    ("Incidents by severity", part_a.by_severity, []),
    ("Unresolved incidents", part_a.unresolved, []),
    ("Register team", part_b.add_team,
     ["Team ID", "Team name", "Specialization", "Available (Yes/No)"]),
    ("Show teams", part_b.display_teams, []),
    ("Check availability", part_b.check, ["Team ID"]),
    ("Assign team", part_b.assign, ["Incident ID", "Team ID"]),
    ("Update response status", part_b.update_status,
     ["Incident ID", "Status (En Route/On Site)"]),
    ("Resolve incident", part_b.resolve, ["Incident ID", "Minutes taken"]),
    ("Top 3 incident types", part_c.top_types, []),
    ("Total incidents", part_c.total, []),
    ("Busiest areas", part_c.busiest_areas, []),
    ("Average response time", part_c.average_time, []),
    ("Most active team", part_c.active_team, []),
    ("Resolution percentage", part_c.resolution_percentage, []),
    ("Area report", part_d.area_report, []),
    ("Performance report", part_d.performance_report, []),
    ("Save records", part_d.save, []),
    ("Load records", part_d.load, []),
]
