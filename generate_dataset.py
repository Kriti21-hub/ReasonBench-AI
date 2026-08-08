import json
import os

os.makedirs("datasets", exist_ok=True)

CATEGORIES = [
    "Robotics",
    "Coding",
    "Logic",
    "Mathematics",
    "Spatial"
]

TOPICS = {
    "Robotics": [
        "Obstacle Avoidance",
        "Navigation",
        "Localization",
        "SLAM",
        "Battery Management",
        "Sensor Fusion",
        "Path Planning",
        "Human Safety",
        "Fault Recovery",
        "Multi Robot Coordination"
    ],

    "Coding": [
        "Python",
        "Algorithms",
        "Data Structures",
        "Debugging",
        "Complexity",
        "OOP",
        "Recursion",
        "Searching",
        "Sorting",
        "Dynamic Programming"
    ],

    "Logic": [
        "Deduction",
        "Pattern Recognition",
        "Critical Thinking",
        "Inference",
        "Puzzles",
        "Decision Making",
        "Truth Tables",
        "Reasoning",
        "Sequences",
        "Statements"
    ],

    "Mathematics": [
        "Algebra",
        "Geometry",
        "Probability",
        "Calculus",
        "Statistics",
        "Linear Algebra",
        "Trigonometry",
        "Optimization",
        "Arithmetic",
        "Graphs"
    ],

    "Spatial": [
        "Rotation",
        "Mirror Images",
        "3D Objects",
        "Mental Rotation",
        "Directions",
        "Maps",
        "Navigation",
        "Shapes",
        "Perspective",
        "Visualization"
    ]
}

DIFFICULTIES = [
    "Easy",
    "Medium",
    "Hard",
    "Expert"
]


def create_question(idx, category, topic, difficulty):

    return {
        "id": idx,
        "category": category,
        "difficulty": difficulty,
        "topic": topic,

        "question":
        f"This is a {difficulty} {topic} reasoning question in {category}. Explain the best solution.",

        "reference_solution":
        f"A complete expert solution for {topic} should include logical reasoning, safety (if applicable), efficiency and justification.",

        "skills": [
            topic,
            "Reasoning",
            "Decision Making"
        ]
    }


for category in CATEGORIES:

    dataset = []

    idx = 1

    for difficulty in DIFFICULTIES:

        for topic in TOPICS[category]:

            dataset.append(
                create_question(
                    idx,
                    category,
                    topic,
                    difficulty
                )
            )

            idx += 1

    filename = f"datasets/{category.lower()}.json"

    with open(filename, "w") as f:
        json.dump(dataset, f, indent=4)

    print(f"Created {filename}")

print("All datasets generated successfully!")