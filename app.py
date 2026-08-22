import streamlit as st
import ollama

# Import the specialized agents
from parser_agent import parse_request
from executor_agent import execute_calculation
from verifier_agent import verify_result

# --- Streamlit UI ---
st.set_page_config(page_title="Multi-Agent Math System", page_icon="🤖", layout="centered")

st.title("🤖 Multi-Agent Math System")
st.markdown("This system uses a pipeline of three specialized agents with session memory and a feedback loop.")

# Settings in Sidebar
with st.sidebar:
    st.header("Settings")
    model_name = st.text_input("Ollama Model", value="llama3.1")
    st.info("Pipeline: Parser 🔄 Executor ➡️ Verifier")

    # Add a button to clear memory
    if st.button("Clear Calculation Memory"):
        st.session_state.current_value = None
        st.success("Memory cleared!")

# Session State Initialization
if "messages" not in st.session_state:
    st.session_state.messages = []

if "current_value" not in st.session_state:
    st.session_state.current_value = None

# Display Current Memory in UI
if st.session_state.current_value is not None:
    st.info(f"Current Session Value: **{st.session_state.current_value}**")

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What is 15% of 450?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        # Capture the value BEFORE the new calculation starts
        # This is critical for the Verifier to understand relative requests
        previous_value = st.session_state.current_value

        with st.status("🤖 Agents are working...", expanded=True) as status:

            # --- LOOP BETWEEN PARSER AND EXECUTOR ---
            max_retries = 3
            attempt = 0
            formula = None
            result = None
            feedback = None

            while attempt < max_retries:
                attempt += 1
                st.write(f"🔄 **Attempt {attempt}:** Parsing and Executing...")

                # AGENT 1: THE PARSER (Passing current_value for session memory)
                formula = parse_request(
                    model_name,
                    prompt,
                    feedback=feedback,
                    current_value=previous_value
                )
                st.write(f"📝 Parser Result: `{formula}`")

                # AGENT 2: THE EXECUTOR
                result = execute_calculation(model_name, formula)

                # Check if the result is an "Invalid characters" error
                if "Error: Invalid characters" in result:
                    st.error(f"❌ Executor failed: {result}")
                    feedback = f"The formula `{formula}` contains invalid characters. Please use only 0-9, +, -, *, /, (, ), . and whitespace."
                    st.write(f"💬 Feedback sent to Parser: {feedback}")
                    continue # Retry with feedback
                else:
                    st.write(f"⚙️ Executor Result: `{result}`")
                    break # Success!

            if attempt == max_retries and (result is None or "Error: Invalid characters" in result):
                st.error("Maximum retries reached. The agent could not produce a valid formula.")
                final_answer = "I'm sorry, I tried several times but couldn't translate your request into a formula my calculator understands."
                status.update(label="❌ Process Failed", state="error", expanded=False)
            else:
                # --- AGENT 3: THE VERIFIER ---
                st.write("✅ **Agent 3 (Verifier):** Checking for correctness...")
                # Pass the previous_value so the verifier understands context like "plus two"
                final_answer = verify_result(model_name, prompt, formula, result, previous_value=previous_value)

                # SUCCESS: Update session memory with the new result
                try:
                    if "Error" not in result:
                        st.session_state.current_value = result
                except Exception:
                    pass

                status.update(label="✅ Process Complete!", state="complete", expanded=False)

        st.markdown(final_answer)
        st.session_state.messages.append({"role": "assistant", "content": final_answer})

        # Rerun to update the "Current Session Value" display at the top
        st.rerun()
