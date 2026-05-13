"""
agents/agent1/src/tools.py
--------------------------
Contains:
  - FIELD_MAP        : alias resolution for A1 story keys
  - map_story_fields : maps raw story_data → WhiteboardState
  - init_whiteboard  : creates whiteboard_store/ and writes whiteboard.json
"""

import json
import logging
import os
from datetime import datetime
from pathlib import Path
from typing import Any

from .state import WhiteboardState

logger = logging.getLogger("tools")

FIELD_MAP: dict[str, str] = {
    "business_impact":       "business_impact",
    "impact":                "business_impact",
    "comms":                 "comms",
    "communication":         "comms",
    "can_summary":           "can_summary",
    "summary":               "can_summary",
    "action_items":          "action_items",
    "actions":               "action_items",
    "chronology_of_events":  "chronology_of_events",
    "events":                "chronology_of_events",
}


def map_story_fields(story_data: dict[str, Any]) -> dict[str, Any]:
    """Map raw A1 story_data keys onto a WhiteboardState-shaped dict."""
    state: dict[str, Any] = {
        "action_items":          [],
        "comms":                 "",
        "business_impact":       "",
        "chronology_of_events":  [],
        "can_summary":           "",
        "unrecognised_fields":   {},
    }

    for raw_key, value in story_data.items():
        normalised = raw_key.strip().lower().replace(" ", "_")
        target = FIELD_MAP.get(normalised)

        if target is None:
            state["unrecognised_fields"][raw_key] = value
            continue

        if target in {"action_items", "chronology_of_events"}:
            if isinstance(value, list):
                state[target] = value
            elif value:
                state[target] = [str(value)]
        else:
            state[target] = str(value) if value is not None else ""

    return state


def init_whiteboard(story_data: dict[str, Any], base_dir: Path) -> Path:
    """
    Initialise whiteboard_store/whiteboard.json at the repo root (base_dir).

    Steps:
      1. Map story_data → WhiteboardState via map_story_fields.
      2. Create base_dir/whiteboard_store/ if it doesn't exist.
      3. Write whiteboard.json with the 5-key schema.

    Returns the Path to the written file.
    """
    state = map_story_fields(story_data)

    store_dir = base_dir / "whiteboard_store"
    store_dir.mkdir(parents=True, exist_ok=True)

    whiteboard_path = store_dir / "whiteboard.json"

    payload = {
        "action_items":          state["action_items"],
        "comms":                 state["comms"],
        "business_impact":       state["business_impact"],
        "chronology_of_events":  state["chronology_of_events"],
        "can_summary":           state["can_summary"],
        "_meta": {
            "initialized_at":       datetime.utcnow().isoformat(timespec="seconds") + "Z",
            "source":               "A1_story_data",
            "unrecognised_fields":  state["unrecognised_fields"],
        },
    }

    with whiteboard_path.open("w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=4, ensure_ascii=False)

    logger.info("whiteboard.json written (%d bytes) → %s",
                os.path.getsize(whiteboard_path), whiteboard_path)

    return whiteboard_path