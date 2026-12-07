"""LangGraph supervisor that routes a question to specialist agents."""
from typing import TypedDict

from langgraph.graph import END, StateGraph

from app.agents import clinical_agent, decision_agent, finance_agent, llm
from app.memory import memory


class State(TypedDict, total=False):
    patient_id: str
    question: str
    messages: list
    route: str
    answer: str


def supervisor(state: State) -> State:
    prompt = (
        "Route this healthcare request to one agent: clinical, finance, or decision.\n"
        f"Request: {state['question']}\nAnswer with one word."
    )
    route = llm.invoke(prompt).content.strip().lower()
    return {"route": route if route in {"clinical", "finance", "decision"} else "decision"}


def save_memory(state: State) -> State:
    memory.save(state["patient_id"], state["question"], state["answer"])
    return {}


def build_graph():
    g = StateGraph(State)
    g.add_node("supervisor", supervisor)
    g.add_node("clinical", clinical_agent)
    g.add_node("finance", finance_agent)
    g.add_node("decision", decision_agent)
    g.add_node("memory", save_memory)
    g.set_entry_point("supervisor")
    g.add_conditional_edges("supervisor", lambda s: s["route"],
                            {"clinical": "clinical", "finance": "finance", "decision": "decision"})
    for node in ("clinical", "finance", "decision"):
        g.add_edge(node, "memory")
    g.add_edge("memory", END)
    return g.compile()
