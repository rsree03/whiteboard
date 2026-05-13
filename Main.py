"""
main.py
-------
A2 – Scribbling Agent | Test Harness
whiteboard_store/whiteboard.json is created in the same directory as this file.

Run:
    python main.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AGENT_DIR = ROOT / "agents" / "agent1"

# Ensure package markers exist so Python treats these as importable packages
for pkg in [AGENT_DIR, AGENT_DIR / "src"]:
    init = pkg / "__init__.py"
    if not init.exists():
        init.touch()

sys.path.insert(0, str(AGENT_DIR))

from src.agent import WhiteboardAgent  # noqa: E402

# ---------------------------------------------------------------------------
# Mock A1 story data
# ---------------------------------------------------------------------------
MOCK_STORY_DATA = {
    "impact":        "Payment service degraded for ~2 300 customers between 14:05–14:47 UTC",
    "communication": "P1 bridge opened at 14:08 UTC; stakeholders notified via #incident-comms",
    "can_summary":   "Root cause: misconfigured rate-limit on payments-gateway after v3.4.1 deploy. "
                     "Rolled back to v3.4.0. Permanent fix tracked in JIRA-4821.",
    "action_items": [
        "Rollback payments-gateway to v3.4.0  [DONE]",
        "Post-incident review scheduled for 2026-05-15  [PENDING]",
        "Update runbook with rate-limit validation step  [PENDING]",
    ],
    "events": [
        "14:05 UTC – First alert fired (error-rate > 5 %)",
        "14:08 UTC – Incident bridge opened",
        "14:22 UTC – Root cause identified",
        "14:39 UTC – Rollback initiated",
        "14:47 UTC – Service fully restored",
    ],
    "app_name": "payments-gateway",
    "severity":  "P1",
}

# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("Running A2 – Scribbling Agent initialisation …\n")

    agent = WhiteboardAgent(base_dir=ROOT)
    output_path = agent.initialize_whiteboard(MOCK_STORY_DATA)
    print(f"whiteboard.json → {output_path}\n")
    print(output_path.read_text())