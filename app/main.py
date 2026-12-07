from fastapi import FastAPI
from pydantic import BaseModel

from app.graph import build_graph
from app.guardrails import check_input, check_output
from app.observability import trace

app = FastAPI(title="Healthcare Agentic AI Platform")
graph = build_graph()


class Query(BaseModel):
    patient_id: str
    question: str


@app.post("/query")
@trace("query")
def query(q: Query):
    safe_q = check_input(q.question)
    result = graph.invoke({"patient_id": q.patient_id, "question": safe_q, "messages": []})
    return {"answer": check_output(result["answer"]), "route": result["route"]}
