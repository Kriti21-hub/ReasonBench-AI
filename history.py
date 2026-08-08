import os
import pandas as pd

HISTORY_FILE = "evaluation_history.csv"


def load_history():

    if os.path.exists(HISTORY_FILE):
        return pd.read_csv(HISTORY_FILE)

    return pd.DataFrame(
        columns=[
            "Category",
            "Difficulty",
            "Score"
        ]
    )


def save_result(category, difficulty, score):

    history = load_history()

    history.loc[len(history)] = [
        category,
        difficulty,
        score
    ]

    history.to_csv(
        HISTORY_FILE,
        index=False
    )