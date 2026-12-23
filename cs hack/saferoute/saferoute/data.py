# Shared data used by every part
incidents = {}      # incident ID -> incident details
teams = {}          # team ID -> team details
assignments = []    # one dictionary for each team assignment

SEVERITY = ["Low", "Medium", "High", "Critical"]


def show(records):
    """Turn a list of dictionaries into readable text."""
    lines = []
    for record in records:
        lines.append(" | ".join(f"{key}: {value}" for key, value in record.items()))
    return "\n".join(lines) or "No records found."
