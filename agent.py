import os
import sys

from langchain.agents import create_agent
from pydantic import BaseModel, Field, ValidationError, field_validator


class AgentRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=2_000)

    @field_validator("prompt", mode="before")
    @classmethod
    def normalize_prompt(cls, value: object) -> object:
        return value.strip() if isinstance(value, str) else value


def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b


def main() -> None:
    raw_prompt = " ".join(sys.argv[1:]) or "What is 12 multiplied by 7?"
    try:
        request = AgentRequest(prompt=raw_prompt)
    except ValidationError as exc:
        raise SystemExit(f"Invalid prompt:\n{exc}") from exc

    if not os.environ.get("OPENAI_API_KEY"):
        raise SystemExit("Set OPENAI_API_KEY before running this agent.")

    agent = create_agent(
        model="openai:gpt-5.4-mini",
        tools=[multiply],
        system_prompt="You are a concise assistant. Use tools when helpful.",
    )

    result = agent.invoke(
        {"messages": [{"role": "user", "content": request.prompt}]}
    )
    final_message = result["messages"][-1]
    print(final_message.text)


if __name__ == "__main__":
    main()
