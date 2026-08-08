import json
from evaluator import model

# ==========================================================
# DEVELOPMENT MODE
# ==========================================================

# True  -> No Gemini API calls (recommended while building UI)
# False -> Uses Gemini API for real evaluation

DEVELOPMENT_MODE = True


# ==========================================================
# Score Answer
# ==========================================================

def score_answer(question_data, ai_answer):

    # ------------------------------------------------------
    # Development Mode
    # ------------------------------------------------------

    if DEVELOPMENT_MODE:

        return {
            "logical_correctness": 5,
            "completeness": 5,
            "clarity": 5,
            "efficiency": 5,
            "edge_cases": 5,
            "hallucination_risk": "Low",
            "overall_score": 98,
            "strengths": [
                "Excellent logical reasoning.",
                "Complete answer covering all major points.",
                "Clear and well-structured explanation."
            ],
            "weaknesses": [
                "Minor optimization opportunities."
            ],
            "suggestions": [
                "Include additional implementation details for production systems."
            ],
            "verdict": "Excellent"
        }

    # ------------------------------------------------------
    # Production Mode
    # ------------------------------------------------------

    question = question_data["question"]

    reference = question_data["reference_solution"]

    rubric = question_data.get(
        "rubric",
        {
            "logical_correctness": 5,
            "completeness": 5,
            "clarity": 5,
            "efficiency": 5,
            "edge_cases": 5
        }
    )

    prompt = f"""
You are an expert evaluator for AI reasoning benchmarks.

Evaluate the AI answer according to the rubric.

QUESTION
--------
{question}

REFERENCE SOLUTION
------------------
{reference}

RUBRIC
-------
Logical Correctness: {rubric["logical_correctness"]}
Completeness: {rubric["completeness"]}
Clarity: {rubric["clarity"]}
Efficiency: {rubric["efficiency"]}
Edge Cases: {rubric["edge_cases"]}

AI ANSWER
---------
{ai_answer}

Return ONLY valid JSON.

{{
  "logical_correctness": 5,
  "completeness": 5,
  "clarity": 5,
  "efficiency": 5,
  "edge_cases": 5,
  "hallucination_risk": "Low",
  "overall_score": 92,
  "strengths": [],
  "weaknesses": [],
  "suggestions": [],
  "verdict": ""
}}

Do NOT return markdown.
Do NOT return ```json.
Return JSON only.
"""

    try:

        response = model.generate_content(prompt)

        text = response.text.strip()

        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

        return json.loads(text)

    except Exception as e:

        print(e)

        return {
            "logical_correctness": 0,
            "completeness": 0,
            "clarity": 0,
            "efficiency": 0,
            "edge_cases": 0,
            "hallucination_risk": "Unknown",
            "overall_score": 0,
            "strengths": [],
            "weaknesses": [
                "Evaluation failed."
            ],
            "suggestions": [
                "Retry later."
            ],
            "verdict": "Failed"
        }