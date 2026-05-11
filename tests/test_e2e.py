import pytest
from httpx import ASGITransport, AsyncClient

from src.main import app


@pytest.mark.asyncio
async def test_command_upper_transforms_message_into_uppercase():
    msg = "make THis message UPPER please!"
    expected = msg.upper()

    # Simulate a system prompt that forces the LLM to uppercase the input
    # In the future we might want a dedicated command route or node,
    # but for now we'll just test the /chat endpoint.
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        response = await ac.post(
            "/chat",
            json={"question": msg},
        )

    assert response.status_code == 200
    assert response.json()["answer"] == expected
