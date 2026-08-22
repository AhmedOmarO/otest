import ollama
import re

# --- Tool Implementation ---
def calculate(expression: str):
    """Evaluates a mathematical expression and returns the result."""
    if not re.match(r'^[0-9+\-*/().\s]+$', expression):
        return "Error: Invalid characters. Please provide a simple mathematical expression using only numbers and +, -, *, /."

    try:
        result = eval(expression, {"__builtins__": {}})
        return str(result)
    except Exception as e:
        return f"Error: {str(e)}"

# --- Tool Definition ---
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "A calculator tool that evaluates mathematical expressions.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "The mathematical expression to evaluate.",
                    }
                },
                "required": ["expression"],
            },
        },
    }
]

def execute_calculation(model_name, formula):
    """
    Uses the calculator tool to solve the provided formula.
    """
    executor_messages = [
        {"role": "system", "content": "You are a Tool Executor. Use the 'calculate' tool to solve the provided formula. Return the result."},
        {"role": "user", "content": f"Calculate this: {formula}"}
    ]

    response = ollama.chat(model=model_name, messages=executor_messages, tools=TOOLS)

    result = "Error"
    if response['message'].get('tool_calls'):
        tool_call = response['message']['tool_calls'][0]
        expr = tool_call['function']['arguments'].get('expression', formula)
        result = calculate(expr)
    else:
        result = response['message'].get('content', "Calculation failed")

    return result
