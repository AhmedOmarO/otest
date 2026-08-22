# 🦙 Ollama Multi-Agent Calculator

This project demonstrates the evolution of a mathematical assistant, moving from a simple calculator to a sophisticated multi-agent pipeline using **Ollama** and **Streamlit**.

## 🚀 Project Evolution

The development of this system happened in three distinct phases:

### Step 1: Simple Calculator
The project started as a basic calculator application.
- **Functionality**: User provides two numbers and selects an operation (Add, Subtract, Multiply, Divide).
- **Mechanism**: Standard Python arithmetic operations.
- **UI**: Simple input fields and a calculation button.

### Step 2: Agent with Tool Calling
We then evolved the system into an AI-powered agent that can understand natural language.
- **Functionality**: Users can ask questions like *"What is 15% of 450?"*.
- **Mechanism**: The AI doesn't just guess the answer; it uses a **Tool Calling** loop.
    - **Tool**: A `calculate` function that takes a mathematical expression.
    - **Logic**: The AI analyzes the request, decides to call the `calculate` tool, and uses the tool's result to formulate a natural response.
- **Strictness**: Implemented a "Tool-Only" restriction—the agent is forbidden from answering unless it successfully uses the calculator tool.

### Step 3: 3-Agent Pipeline (One Direction)
To maximize accuracy and reliability, we transitioned to a modular multi-agent architecture where three specialized agents work in a linear pipeline.

**The Pipeline Flow:**
`User Input` $\rightarrow$ `Parser Agent` $\rightarrow$ `Executor Agent` $\rightarrow$ `Verifier Agent` $\rightarrow$ `Final Answer`

1.  **Parser Agent (`parser_agent.py`)**: Translates natural language (e.g., *"Half of 100"*) into a pure mathematical formula (`100 / 2`).
2.  **Executor Agent (`executor_agent.py`)**: Takes the formula and uses the `calculate` tool to compute the precise numerical result.
3.  **Verifier Agent (`verifier_agent.py`)**: Acts as a quality gate. It reviews the original request, the formula used, and the result to ensure no hallucinations or parsing errors occurred before the final answer is sent to the user.

### Step 4: Interactive Feedback Loop
We introduced a recursive feedback mechanism between the Parser and the Executor to handle formatting errors automatically.

**The Feedback Flow:**
`User Input` $\rightarrow$ `Parser` $\rightleftharpoons$ `Executor` $\rightarrow$ `Verifier` $\rightarrow$ `Final Answer`

- **The Conflict**: If the Parser uses unsupported symbols (like `^` for exponents) that the Executor's safety regex rejects, the Executor returns a specific "Invalid characters" error.
- **The Loop**: Instead of failing, the system captures this error and sends it back to the Parser as **Feedback**.
- **The Correction**: The Parser receives the feedback (e.g., *"Formula '2^3' contains invalid characters"*) and re-attempts the translation using only supported operators (e.g., `2 * 2 * 2`).
- **The Result**: This ensures the system is self-healing and can resolve its own formatting mistakes before ever reaching the Verifier.


## 🛠️ Technical Stack
- **LLM**: [Ollama](https://ollama.com/) (Recommended: `llama3.1`)
- **Frontend**: [Streamlit](https://streamlit.io/)
- **Language**: Python

## 🏃 How to Run
1. **Install Ollama** and pull the model:
   ```bash
   ollama pull llama3.1
   ```
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the App**:
   ```bash
   streamlit run app.py
   ```
