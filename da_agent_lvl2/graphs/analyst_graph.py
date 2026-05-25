from langgraph.graph import StateGraph, END

from state.analyst_state import AnalystState

from agents.planner import planner_agent
from agents.coder import coder_agent
from agents.debugger import debugger_agent
from agents.reporter import reporter_agent

from tools.explorer import run_exploration
from tools.sandbox import run_code


def exploration_node(state):

    results = run_exploration()

    state["exploration_results"] = results

    return state


def execution_node(state):

    result = run_code(state["generated_code"])

    state["execution_output"] = result["stdout"]

    state["execution_error"] = result["stderr"]

    state["execution_warnings"] = result["warnings"]

    state["success"] = result["success"]

    return state


def router(state):

    if state["success"]:
        return "reporter"

    if state["retry_count"] >= 3:
        return "reporter"

    return "debugger"


builder = StateGraph(AnalystState)

builder.add_node("explorer", exploration_node)

builder.add_node("planner", planner_agent)

builder.add_node("coder", coder_agent)

builder.add_node("executor", execution_node)

builder.add_node("debugger", debugger_agent)

builder.add_node("reporter", reporter_agent)

builder.set_entry_point("explorer")

builder.add_edge("explorer", "planner")

builder.add_edge("planner", "coder")

builder.add_edge("coder", "executor")

builder.add_conditional_edges(
    "executor",
    router,
    {
        "debugger": "debugger",
        "reporter": "reporter"
    }
)

builder.add_edge("debugger", "executor")

builder.add_edge("reporter", END)

graph = builder.compile()