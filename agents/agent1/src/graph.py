from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage
from langgraph.checkpoint.memory import MemorySaver
import time
import os

from .state import WhiteboardState
from .prompts import SYSTEM_PROMPT

llm = ChatOllama(
    model="gpt-oss:20b-cloud",
    base_url=os.getenv("OLLAMA_BASE_URL"),
    headers={"Authorization": f"Bearer {os.getenv('OLLAMA_API_KEY')}"},
    temperature=0
)


def build_graph(mcp_tools):
    """Dynamically builds the LangGraph with tools fetched from the MCP Server."""
    llm_with_tools = llm.bind_tools(mcp_tools)

    async def agent_node(state: WhiteboardState):
        messages = state["messages"]

        if not isinstance(messages[0], SystemMessage):
            messages = [SystemMessage(content=SYSTEM_PROMPT)] + list(messages)

        start_time = time.perf_counter()
        response = await llm_with_tools.ainvoke(messages)
        latency = time.perf_counter() - start_time

        if response.tool_calls:
            for tc in response.tool_calls:
                print(f"\n[DEBUG] LLM DECISION: Calling tool '{tc['name']}'")
                print(f"[DEBUG] LLM ARGS: {tc['args']}")
        else:
            print(f"\n[DEBUG] LLM FINAL RESPONSE AG1: {response.content[:250]}...\n")
        print(f"    ⏱️  [LLM Latency: {latency:.2f} seconds]")

        return {"messages": [response]}

    def should_continue(state: WhiteboardState):
        if state["messages"][-1].tool_calls:
            return "tools"
        return END

    workflow = StateGraph(WhiteboardState)
    workflow.add_node("agent", agent_node)
    workflow.add_node("tools", ToolNode(mcp_tools))
    workflow.set_entry_point("agent")
    workflow.add_conditional_edges("agent", should_continue, {"tools": "tools", END: END})
    workflow.add_edge("tools", "agent")

    memory = MemorySaver()
    return workflow.compile(checkpointer=memory)