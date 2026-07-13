import os
import sys

from langchain.agents import create_agent


def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b


def main() -> None:
    if not os.environ.get("OPENAI_API_KEY"):
        raise SystemExit("Set OPENAI_API_KEY before running this agent.")

    agent = create_agent(
        model="openai:gpt-5.4-mini",
        tools=[multiply],
        system_prompt="You are a concise assistant. Use tools when helpful.",
    )

    prompt = " ".join(sys.argv[1:]) or "What is 12 multiplied by 7?"
    result = agent.invoke(
        {"messages": [{"role": "user", "content": prompt}]}
    )
    final_message = result["messages"][-1]
    print(final_message.text)


if __name__ == "__main__":
    main()
