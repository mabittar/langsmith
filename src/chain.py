"""
LangChain chain factory.

Creates a simple LLM chain backed by OpenRouter (OpenAI-compatible API).
"""

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from .config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, OPENROUTER_MODEL


def get_llm(
    temperature: float = 0.7,
) -> ChatOpenAI:
    """Return a ChatOpenAI instance pointed at OpenRouter."""
    return ChatOpenAI(
        base_url=OPENROUTER_BASE_URL,
        api_key=OPENROUTER_API_KEY,
        model=OPENROUTER_MODEL,
        temperature=temperature,
    )


def get_chain(
    system_prompt: str = "You are a helpful assistant.",
    temperature: float = 0.7,
) -> tuple[any, str]:
    """
    Build a simple LCEL chain: prompt → LLM → string output.

    Args:
        system_prompt: System message that sets the assistant's behaviour.
        temperature: Sampling temperature.

    Returns:
        A runnable chain that accepts {"question": str} and returns str.
    """
    llm = get_llm(temperature=temperature)

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{question}"),
        ]
    )

    chain = prompt | llm | StrOutputParser()
    return chain, llm.model
