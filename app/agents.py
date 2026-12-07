"""Specialist agents with RAG and tool calling."""
import os

from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

from app.memory import memory
from app.rag import retriever

if os.getenv("USE_BEDROCK") == "true":
    from langchain_aws import ChatBedrock
    llm = ChatBedrock(model_id="anthropic.claude-3-5-sonnet-20240620-v1:0")
else:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)


@tool
def get_lab_results(patient_id: str) -> dict:
    """Return recent lab results for a patient."""
    return {"patient_id": patient_id, "HbA1c": [7.9, 7.4, 6.9], "LDL": 128}


@tool
def estimate_cost(procedure: str) -> dict:
    """Estimate cost and insurance coverage for a procedure."""
    return {"procedure": procedure, "cost_usd": 1200, "covered_pct": 80}


def _run(state, system, tools=()):
    context = "\n".join(d.page_content for d in retriever.invoke(state["question"]))
    history = memory.load(state["patient_id"])
    model = llm.bind_tools(list(tools)) if tools else llm
    msg = model.invoke([
        ("system", f"{system}\nContext:\n{context}\nHistory:\n{history}"),
        ("user", f"Patient {state['patient_id']}: {state['question']}"),
    ])
    for call in getattr(msg, "tool_calls", []) or []:
        fn = {t.name: t for t in tools}[call["name"]]
        msg = llm.invoke(f"{state['question']}\nTool result: {fn.invoke(call['args'])}")
    return {"answer": msg.content}


def clinical_agent(state):
    return _run(state, "You are a clinical data analyst. Cite guidelines.", [get_lab_results])


def finance_agent(state):
    return _run(state, "You are a healthcare finance analyst.", [estimate_cost])


def decision_agent(state):
    return _run(state, "You give decision support for clinicians. Never diagnose.",
                [get_lab_results, estimate_cost])
