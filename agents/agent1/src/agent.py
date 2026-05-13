"""
agents/agent1/src/agent.py
--------------------------
WhiteboardAgent — A2 Scribbling Agent.
Delegates all initialisation logic to tools.init_whiteboard.
"""

import logging
from pathlib import Path
from typing import Any

from .tools import init_whiteboard

logger = logging.getLogger("WhiteboardAgent")


class WhiteboardAgent:
    """
    A2 – Scribbling Agent.

    Parameters
    ----------
    base_dir : Path
        Repo root — whiteboard_store/ will be created here.
    """

    def __init__(self, base_dir: Path) -> None:
        self.base_dir = Path(base_dir)
        logger.info("WhiteboardAgent ready  |  base → %s", self.base_dir)

    def initialize_whiteboard(self, story_data: dict[str, Any]) -> Path:
        """Run A2 initialisation and return the path to whiteboard.json."""
        if not isinstance(story_data, dict):
            raise TypeError(f"story_data must be a dict, got {type(story_data).__name__!r}")
        return init_whiteboard(story_data, self.base_dir)