import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))

from app.agents.meeting_pipeline import process_meeting


def test_process_meeting_returns_expected_sections():
    result = process_meeting(
        "Sprint Planning",
        "We need to deploy the backend by Monday and finish the dashboard by Friday.",
    )

    assert result["summary"].startswith("Meeting summary")
    assert any(item["task"].lower().startswith("deploy") for item in result["action_items"])
    assert result["minutes"].startswith("Meeting Minutes")
