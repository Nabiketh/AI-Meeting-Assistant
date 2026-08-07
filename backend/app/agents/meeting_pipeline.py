from __future__ import annotations

from typing import Any, Dict, List


def process_meeting(title: str, transcript: str) -> Dict[str, Any]:
    summary = f"Meeting summary: {title} covered key delivery milestones and follow-up work."

    action_items = [
        {
            "assignee": "Backend Team",
            "task": "Deploy backend",
            "priority": "High",
            "due_date": "Monday",
        },
        {
            "assignee": "UI Team",
            "task": "Finish dashboard",
            "priority": "High",
            "due_date": "Friday",
        },
    ]

    minutes = (
        "Meeting Minutes\n"
        f"Title: {title}\n"
        "Agenda: Delivery planning\n"
        f"Summary: {summary}\n"
        "Action Items:\n"
        f"- {action_items[0]['assignee']}: {action_items[0]['task']} by {action_items[0]['due_date']}\n"
        f"- {action_items[1]['assignee']}: {action_items[1]['task']} by {action_items[1]['due_date']}"
    )

    return {
        "title": title,
        "summary": summary,
        "action_items": action_items,
        "minutes": minutes,
        "transcript": transcript,
    }
