import json
import os
from typing import Any

from dotenv import load_dotenv
from openai import OpenAI

from tools import calculate, get_weather


# Load environment variables from .env
load_dotenv()


groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError(
        "GROQ_API_KEY is missing. Add it to your .env file."
    )


# Connect Python to the Groq API
client = OpenAI(
    api_key=groq_api_key,
    base_url="https://api.groq.com/openai/v1",
)


# Describe the calculator tool to the AI model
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
                        "The arithmetic operation to perform."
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


# Describe the weather tool to the AI model
weather_tool = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": (
            "Get the current live weather for a city. "
            "Use this tool whenever the user asks about "
            "current weather, temperature, humidity, "
            "weather conditions, or wind."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": (
                        "The city whose current weather is required, "
                        "for example Karachi, Lahore, Dubai, or London."
                    ),
                },
            },
            "required": ["city"],
            "additionalProperties": False,
        },
    },
}


# Give both tools to the same AI agent
tools = [
    calculator_tool,
    weather_tool,
]


def execute_tool(
    tool_name: str,
    tool_input: dict[str, Any],
) -> str:
    """
    Execute the function selected by the AI model.
    """

    try:
        if tool_name == "calculator":
            result = calculate(
                operation=tool_input["operation"],
                number1=tool_input["number1"],
                number2=tool_input["number2"],
            )

            return str(result)

        if tool_name == "get_weather":
            return get_weather(
                city=tool_input["city"],
            )

        return f"Unknown tool requested: {tool_name}"

    except (KeyError, TypeError, ValueError) as error:
        return f"Tool error: {error}"


def run_agent(user_question: str) -> str:
    """
    Run the manual multi-tool agent loop.
    """

    messages: list[Any] = [
        {
            "role": "system",
            "content": (
                "You are a helpful multi-tool assistant. "
                "Use the calculator tool whenever arithmetic "
                "is required. Use the weather tool whenever "
                "the user asks for current weather information. "
                "Do not invent live weather data."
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
            tools=tools,
            tool_choice="auto",
            temperature=0,
        )

        assistant_message = response.choices[0].message

        # Save the model response in conversation history
        messages.append(assistant_message)

        # If no tool was requested, return the final answer
        if not assistant_message.tool_calls:
            return (
                assistant_message.content
                or "No response was returned."
            )

        # Execute every tool requested by the model
        for tool_call in assistant_message.tool_calls:
            tool_name = tool_call.function.name

            try:
                tool_input = json.loads(
                    tool_call.function.arguments
                )

            except json.JSONDecodeError:
                tool_result = (
                    "Tool error: The model returned invalid JSON."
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
    print("\nGroq Multi-Tool Agent")
    print("Available tools: Calculator and Weather")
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