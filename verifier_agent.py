import ollama

def verify_result(model_name, prompt, formula, result, previous_value=None):
    """
    Verifies if the formula and result correctly answer the original request,
    considering the previous session value for relative requests.
    """
    context_str = ""
    if previous_value is not None:
        context_str = f"Session Memory (Value before this request): {previous_value}\n"

    verifier_prompt = (
        f"You are a Math Verifier. Your job is to ensure the calculation is correct based on the request and the current session memory.\n\n"
        f"{context_str}"
        f"Original Request: {prompt}\n"
        f"Parsed Formula: {formula}\n"
        f"Calculated Result: {result}\n\n"
        f"Verification Rules:\n"
        f"1. If the request was relative (e.g., 'plus 2'), check if the formula correctly uses the session memory value.\n"
        f"2. Verify the math in the formula is correct.\n"
        f"3. Verify the result matches the formula.\n\n"
        f"If everything is correct, provide the final answer in a friendly, natural way. "
        f"If there is a mistake, explain exactly what went wrong and provide the correct answer."
    )
    response = ollama.generate(model=model_name, prompt=verifier_prompt)
    return response['response']
