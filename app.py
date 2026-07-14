import json
import os
from typing import Any

from dotenv import load_dotenv
from openai import OpenAI

from tools import calculate


# Load variables from the .env file
load_dotenv()


api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError(
        "GROQ_API_KEY is missing. Add it to your .env file."
    )


# Connect the OpenAI-compatible client to Groq
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1",
)


# This describes the calculator tool to the AI model
calculator_tool = {
    "type": "function",
    "function": {
        "name": "calculator",
        "description": (
            "Perform accurate basic arithmetic operations. "
            "Use this tool for addition, subtraction, "
            "multiplication, and division."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "operation": {
                    "type": "string",
                    "enum": [
                        "add",
                        "subtract",
                        "multiply",
                        "divide",
                    ],
                    "description": (
                        "The mathematical operation to perform."
                    ),
                },
                "number1": {
                    "type": "number",
                    "description": "The first number.",
                },
                "number2": {
                    "type": "number",
                    "description": "The second number.",
                },
            },
            "required": [
                "operation",
                "number1",
                "number2",
            ],
            "additionalProperties": False,
        },
    },
}


def execute_tool(
    tool_name: str,
    tool_input: dict[str, Any],
) -> str:
    """Execute the tool requested by the AI model."""

    if tool_name != "calculator":
        return f"Unknown tool requested: {tool_name}"

    try:
        result = calculate(
            operation=tool_input["operation"],
            number1=tool_input["number1"],
            number2=tool_input["number2"],
        )

        return str(result)

    except (KeyError, TypeError, ValueError) as error:
        return f"Calculator error: {error}"


def run_agent(user_question: str) -> str:
    """Run the manual tool-calling loop."""

    messages: list[Any] = [
        {
            "role": "system",
            "content": (
                "You are a helpful assistant. "
                "Use the calculator tool whenever arithmetic "
                "is required. Do not calculate arithmetic yourself."
            ),
        },
        {
            "role": "user",
            "content": user_question,
        },
    ]

    while True:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            tools=[calculator_tool],
            tool_choice="auto",
            temperature=0,
        )

        assistant_message = response.choices[0].message

        # Preserve the assistant message, including any tool request
        messages.append(assistant_message)

        # No tool call means the model has produced its final answer
        if not assistant_message.tool_calls:
            return assistant_message.content or "No response was returned."

        # Execute every tool requested by the model
        for tool_call in assistant_message.tool_calls:
            tool_name = tool_call.function.name

            try:
                tool_input = json.loads(
                    tool_call.function.arguments
                )
            except json.JSONDecodeError:
                tool_result = (
                    "Tool error: The model returned invalid JSON arguments."
                )
            else:
                print(f"\nTool requested: {tool_name}")
                print(f"Tool input: {tool_input}")

                tool_result = execute_tool(
                    tool_name=tool_name,
                    tool_input=tool_input,
                )

                print(f"Tool result: {tool_result}")

            # Send the tool result back to the model
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": tool_result,
                }
            )


def main() -> None:
    print("\nGroq Calculator Agent")
    print("Type 'exit' to stop.\n")

    while True:
        user_question = input("You: ").strip()

        if user_question.lower() in {"exit", "quit"}:
            print("Agent closed.")
            break

        if not user_question:
            print("Please enter a question.\n")
            continue

        try:
            answer = run_agent(user_question)
            print(f"\nAgent: {answer}\n")

        except Exception as error:
            print(f"\nApplication error: {error}\n")


if __name__ == "__main__":
    main()