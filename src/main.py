"""
FastAPI application – exposes the LangChain chain as an HTTP endpoint.
"""

import logging

from fastapi import FastAPI
from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel, Field

from .graph import get_graph

logger = logging.getLogger(__name__)

# ── App ──────────────────────────────────────────────────────────────
app = FastAPI(
    title="LangChain Intro API",
    description="A minimal FastAPI wrapper around a LangChain LCEL chain, "
    "using OpenRouter as the LLM provider.",
    version="0.1.0",
)


# ── Request / Response schemas ───────────────────────────────────────
class ChatRequest(BaseModel):
    """Payload sent by the client."""

    question: str = Field(
        ...,
        min_length=1,
        examples=["What is LangChain?"],
        description="The user's question to send to the LLM.",
    )
    system_prompt: str = Field(
        default="You are a helpful assistant.",
        examples=["You are a helpful assistant."],
        description="Optional system prompt to customise the assistant's behaviour.",
    )
    temperature: float = Field(
        default=0.7,
        ge=0.0,
        le=2.0,
        description="Sampling temperature (0 = deterministic, 2 = very creative).",
    )


class ChatResponse(BaseModel):
    """Payload returned to the client."""

    answer: str
    model: str | None = None


class ErrorResponse(BaseModel):
    """Payload returned to the client."""

    error: str


# ── Routes ───────────────────────────────────────────────────────────
@app.get("/health")
async def health_check():
    """Simple health-check endpoint."""
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Send a question to the LLM and return the answer.

    The chain is built on-the-fly so callers can override the system
    prompt, model, and temperature per request.
    """
    try:
        chain = get_graph(request.temperature)
        result = await chain.ainvoke(
            {
                "system": [SystemMessage(content=request.system_prompt)],
                "messages": [HumanMessage(content=request.question)],
            }
        )
        return ChatResponse(answer=result.get("output"), model="langgraph-processor")
    except Exception:
        logger.error("Error calling LLM", exc_info=True)
        return ErrorResponse(error="Something went wrong. Please try again later.")
