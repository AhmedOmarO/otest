import ollama

def parse_request(model_name, prompt, feedback=None, current_value=None):
    """
    Translates natural language math requests into a pure mathematical formula.
    Supports session memory via current_value.
    """
    system_instructions = (
        "You are a Math Parser. Your ONLY job is to translate natural language math "
        "requests into a pure mathematical formula for a calculator tool. "
        "Return ONLY the formula, nothing else. No text, no explanation.\n\n"
        "Allowed characters: 0-9, +, -, *, /, (, ), ., and whitespace.\n"
        "IMPORTANT: Do NOT use '^' for exponents. Use multiple multiplications if needed.\n\n"
        "Example: '15% of 450' -> '450 * 0.15'"
    )

    # Add session memory context if available
    if current_value is not None:
        system_instructions += (
            f"\n\nSESSION MEMORY:\n"
            f"The result of the previous calculation is: {current_value}. "
            f"If the user's request is relative (e.g., 'plus two', 'times 5', 'minus 10'), "
            f"incorporate this value into the formula. "
            f"Example: if current value is 10 and user says 'plus 2', result is '10 + 2'."
        )

    if feedback:
        user_content = f"Previous attempt failed. Feedback: {feedback}\nOriginal Request: {prompt}"
    else:
        user_content = f"User Request: {prompt}"

    messages = [
        {"role": "system", "content": system_instructions},
        {"role": "user", "content": user_content}
    ]

    response = ollama.chat(model=model_name, messages=messages)
    return response['message']['content'].strip().replace('`', '')
