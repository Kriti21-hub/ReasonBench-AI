import os
from dotenv import load_dotenv
import google.generativeai as genai

# ==========================================================
# Development Mode
# ==========================================================

# True  -> No Gemini API calls
# False -> Use real Gemini API

DEVELOPMENT_MODE = True

# ==========================================================
# Load Environment
# ==========================================================

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-3.6-flash"
)

# ==========================================================
# Evaluate Question
# ==========================================================

def evaluate_question(question):

    # ------------------------------------------------------
    # Development Mode
    # ------------------------------------------------------

    if DEVELOPMENT_MODE:

        return f"""
### Step-by-Step Reasoning

1. Read and understand the problem.

2. Identify the important concepts and constraints.

3. Break the problem into smaller logical steps.

4. Apply the appropriate reasoning and calculations.

5. Verify the solution for correctness.

### Final Answer

This is a simulated Gemini response generated in Development Mode.
"""

    # ------------------------------------------------------
    # Production Mode
    # ------------------------------------------------------

    prompt = f"""
You are an expert AI reasoning assistant.

Solve the following question.

Question:
{question}

Explain your reasoning step by step.

Finally provide the final answer.
"""

    try:

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        return f"Gemini API Error: {e}"