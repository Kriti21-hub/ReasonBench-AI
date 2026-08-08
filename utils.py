import json
import random
def load_questions(category):
    filename = f"datasets/{category.lower()}.json"

    with open(filename, "r") as file:
        questions = json.load(file)

    return questions
def get_random_question(questions):
    return random.choice(questions)
def filter_by_difficulty(questions, difficulty):
    filtered = []

    for question in questions:
        if question["difficulty"] == difficulty:
            filtered.append(question)

    return filtered