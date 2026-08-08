from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import os
from datetime import datetime

REPORT_DIR = "reports"
os.makedirs(REPORT_DIR, exist_ok=True)


def generate_report(question, ai_answer, reference_solution, report):

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = os.path.join(
    REPORT_DIR,
    f"ReasonBench_Report_{timestamp}.pdf"
)

    styles = getSampleStyleSheet()

    doc = SimpleDocTemplate(filename)

    story = []

    # ----------------------------------------------------
    # Title
    # ----------------------------------------------------

    story.append(
        Paragraph(
            "<b><font size=20>ReasonBench AI Evaluation Report</font></b>",
            styles["Title"],
        )
    )

    story.append(
        Paragraph(
            datetime.now().strftime("%d %B %Y  |  %I:%M %p"),
            styles["BodyText"],
        )
    )

    story.append(Spacer(1, 20))

    # ----------------------------------------------------
    # Question
    # ----------------------------------------------------

    story.append(
        Paragraph("<b>Question</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(question, styles["BodyText"])
    )

    story.append(Spacer(1, 12))

    # ----------------------------------------------------
    # AI Answer
    # ----------------------------------------------------

    story.append(
        Paragraph("<b>AI Answer</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(
            ai_answer.replace("\n", "<br/>"),
            styles["BodyText"],
        )
    )

    story.append(Spacer(1, 12))

    # ----------------------------------------------------
    # Reference Solution
    # ----------------------------------------------------

    story.append(
        Paragraph("<b>Reference Solution</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(
            reference_solution.replace("\n", "<br/>"),
            styles["BodyText"],
        )
    )

    story.append(Spacer(1, 18))

    # ----------------------------------------------------
    # Evaluation Summary
    # ----------------------------------------------------

    story.append(
        Paragraph("<b>Evaluation Summary</b>", styles["Heading2"])
    )

    metrics = [
        f"Overall Score : {report.get('overall_score',0)}/100",
        f"Logical Correctness : {report.get('logical_correctness',0)}/5",
        f"Completeness : {report.get('completeness',0)}/5",
        f"Clarity : {report.get('clarity',0)}/5",
        f"Efficiency : {report.get('efficiency',0)}/5",
        f"Edge Cases : {report.get('edge_cases',0)}/5",
        f"Hallucination Risk : {report.get('hallucination_risk','Unknown')}",
    ]

    for metric in metrics:
        story.append(
            Paragraph(metric, styles["BodyText"])
        )

    story.append(Spacer(1, 18))

    # ----------------------------------------------------
    # Strengths
    # ----------------------------------------------------

    story.append(
        Paragraph("<b>Strengths</b>", styles["Heading2"])
    )

    strengths = report.get("strengths", [])

    if strengths:
        for item in strengths:
            story.append(
                Paragraph("• " + item, styles["BodyText"])
            )
    else:
        story.append(
            Paragraph(
                "No strengths provided.",
                styles["BodyText"],
            )
        )

    story.append(Spacer(1, 18))

    # ----------------------------------------------------
    # Weaknesses
    # ----------------------------------------------------

    story.append(
        Paragraph("<b>Weaknesses</b>", styles["Heading2"])
    )

    weaknesses = report.get("weaknesses", [])

    if weaknesses:
        for item in weaknesses:
            story.append(
                Paragraph("• " + item, styles["BodyText"])
            )
    else:
        story.append(
            Paragraph(
                "No major weaknesses identified.",
                styles["BodyText"],
            )
        )

    story.append(Spacer(1, 18))

    # ----------------------------------------------------
    # Suggestions
    # ----------------------------------------------------

    story.append(
        Paragraph("<b>Suggestions</b>", styles["Heading2"])
    )

    suggestions = report.get("suggestions", [])

    if suggestions:
        for item in suggestions:
            story.append(
                Paragraph("• " + item, styles["BodyText"])
            )
    else:
        story.append(
            Paragraph(
                "No additional suggestions. The response meets the benchmark.",
                styles["BodyText"],
            )
        )

    story.append(Spacer(1, 18))

    # ----------------------------------------------------
    # Verdict
    # ----------------------------------------------------

    story.append(
        Paragraph("<b>Final Verdict</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(
            report.get(
                "verdict",
                "Evaluation completed successfully."
            ),
            styles["BodyText"],
        )
    )

    doc.build(story)

    return filename