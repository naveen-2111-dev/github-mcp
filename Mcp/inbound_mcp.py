from .client import get_mcp_client
import json
from helper.formated_result import format_tool_result

system_prompt = "You are a helpful GitHub assistant."
MODEL = "llama-3.3-70b-versatile"

def mcp_handler(query: str):
    client, tools, mcp_client = get_mcp_client()

    base_messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {"role": "user", "content": query},
    ]

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=base_messages,
            tools=tools,
            tool_choice="auto"
        )
    except Exception:
        response = client.chat.completions.create(
            model=MODEL,
            messages=base_messages,
            tools=tools,
            tool_choice="auto"
        )

    message = response.choices[0].message

    if hasattr(message, "tool_calls") and message.tool_calls:
        tool_call = message.tool_calls[0]

        function_call = getattr(tool_call, "function", None)
        tool_name = getattr(function_call, "name", None) or getattr(tool_call, "name", None)
        tool_args = getattr(function_call, "arguments", None) or getattr(tool_call, "arguments", {})
        if isinstance(tool_args, str):
            tool_args = json.loads(tool_args)

        tool_call_id = getattr(tool_call, "id", None)

        result = mcp_client.call_tool(tool_name, tool_args)

        assistant_tool_call_message = {
            "role": "assistant",
            "content": message.content or "",
            "tool_calls": [
                {
                    "id": tool_call_id,
                    "type": "function",
                    "function": {
                        "name": tool_name,
                        "arguments": json.dumps(tool_args),
                    },
                }
            ],
        }

        final_response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {"role": "user", "content": query},
                assistant_tool_call_message,
                {
                    "role": "tool",
                    "tool_call_id": tool_call_id,
                    "name": tool_name,
                    "content": format_tool_result(result),
                }
            ]
        )

        return final_response

    return response