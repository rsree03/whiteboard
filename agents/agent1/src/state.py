from typing import Annotated, Sequence, TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class WhiteboardState(TypedDict):
    messages:               Annotated[Sequence[BaseMessage], add_messages]
    action_items:           list[str]
    comms:                  str
    business_impact:        str
    chronology_of_events:   list[str]
    can_summary:            str
    unrecognised_fields:    dict