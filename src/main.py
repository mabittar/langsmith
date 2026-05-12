"""
FastAPI application – exposes the LangChain chain as an HTTP endpoint.
"""

from fastapi import FastAPI
from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel, Field

from .graph import GraphProcessor
from .logger import logger
from .middleware import LoggingMiddleware

# ── App ──────────────────────────────────────────────────────────────
app = FastAPI(
    title="LangChain Intro API",
    description="A minimal FastAPI wrapper around a LangChain LCEL chain, "
    "using OpenRouter as the LLM provider.",
    version="0.1.0",
)


# ── Middleware ─────────────────────────────────────────────────────
app.add_middleware(LoggingMiddleware)


# ── Request / Response schemas ───────────────────────────────────────
class ChatRequest(BaseModel):
    """Payload sent by the client."""

    question: str = Field(
        ...,
        min_length=1,
        examples=["MAKE THIS MESSAGE lower PLEASE"],
        description="The user's question to send to the LLM.",
    )
    system_prompt: str | None = Field(
        default=None,
        examples=["You are a helpful assistant."],
        description="Optional system prompt to customise the assistant's behaviour.",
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
        processor = GraphProcessor(logger)
        chain = processor.get_graph()
        messages = {
            "messages": [HumanMessage(content=request.question)],
        }
        if request.system_prompt:
            messages["system"] = [SystemMessage(content=request.system_prompt)]
        result = await chain.ainvoke(messages)
        return ChatResponse(answer=result.get("output"), model="langgraph-processor")
    except Exception:
        logger.error("Error calling LLM", exc_info=True)
        return ErrorResponse(error="Something went wrong. Please try again later.")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
