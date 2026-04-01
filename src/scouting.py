import numpy as np

def calculate_score(df):
    return (
        df["pace"] * 0.25 +
        df["shooting"] * 0.25 +
        df["dribbling"] * 0.25 +
        df["physic"] * 0.25
    )

def calculate_growth(df):
    return df["potential"] - df["overall"]

def calculate_value_score(df):
    return (df["score"] / df["value_eur"]) * 1_000_000

def fit_score(player, profile):
    return np.sqrt(
        (player["pace"] - profile["pace"])**2 +
        (player["shooting"] - profile["shooting"])**2 +
        (player["dribbling"] - profile["dribbling"])**2 +
        (player["physic"] - profile["physic"])**2
    )