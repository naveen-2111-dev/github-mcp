def format_tool_result(result):
    try:
        content = result["choices"][0]["message"].get("content")

        if content:
            return content.strip()

        tool_calls = result["choices"][0]["message"].get("tool_calls")
        if tool_calls:
            return str(tool_calls)[:2000]

        return "No content returned by model."

    except (KeyError, TypeError, IndexError):
        return str(result)[:2000]