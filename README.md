# Healthcare Agentic AI Platform

A multi-agent healthcare automation platform built with **Python, LangGraph, LLMs, RAG, MCP, and AWS**. It routes requests to specialist agents for clinical data analysis, financial insights, and decision support, with guardrails, memory, evaluation, and observability built in.

> Demo project. Not for clinical use.

## Architecture

```
            ┌──────────── FastAPI (/query) ────────────┐
            │                                           │
   Input Guardrails (PII/PHI redaction, scope check)    │
            │                                           │
     LangGraph Supervisor (router) ── Memory (short + long term)
        │            │               │
  Clinical Agent  Finance Agent  Decision-Support Agent
        │            │               │
   RAG Retriever   MCP Tools      RAG + Tools
 (FAISS / OpenSearch) (claims, billing, labs)
            │
   Output Guardrails → Observability (LangSmith / CloudWatch) → Response
```

## Features

- **Multi-agent orchestration** with a LangGraph supervisor and state graph.
- **RAG** over clinical guidelines with embeddings and a vector store (FAISS locally, OpenSearch on AWS).
- **Model Context Protocol (MCP)** server that exposes healthcare tools (patient lookup, claims, cost estimates).
- **Tool calling** through LLM function calls.
- **Memory**: conversation buffer plus persistent per-patient memory (DynamoDB on AWS).
- **Guardrails**: PHI redaction, topic scope checks, and unsafe-advice filtering.
- **LLM evaluation**: faithfulness, relevance, and guardrail pass rate on a golden dataset.
- **Observability**: structured logs, traces, latency, and token metrics.
- **AWS deployment**: Lambda/ECS, Bedrock, S3, DynamoDB, OpenSearch, CloudWatch.

## Project layout

| Path | Purpose |
|------|---------|
| `app/main.py` | FastAPI entry point |
| `app/graph.py` | LangGraph supervisor and agent workflow |
| `app/agents.py` | Clinical, finance, and decision-support agents |
| `app/rag.py` | Document loading, embeddings, retrieval |
| `app/mcp_server.py` | MCP tool server |
| `app/memory.py` | Short- and long-term memory |
| `app/guardrails.py` | Input and output guardrails |
| `app/observability.py` | Tracing and metrics |
| `eval/evaluate.py` | LLM evaluation harness |
| `infra/template.yaml` | AWS SAM deployment template |

## Quick start

```bash
pip install -r requirements.txt
cp .env.example .env   # add your keys
uvicorn app.main:app --reload
```

```bash
curl -X POST localhost:8000/query -H "Content-Type: application/json" \
  -d '{"patient_id": "P001", "question": "Summarize recent HbA1c trend and estimated treatment cost"}'
```

Run evaluation:

```bash
python -m eval.evaluate
```

## Tech stack

Python · LangGraph · LangChain · OpenAI / AWS Bedrock · FAISS / OpenSearch · MCP · FastAPI · AWS (Lambda, S3, DynamoDB, CloudWatch) · Docker
