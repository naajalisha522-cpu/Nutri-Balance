DAILY_GOALS = {
    "calories": 2000,
    "protein": 50,
    "carbs": 250,
    "fat": 70
}


def recommend_next_meal(intake):
    """
    Rule-based recommendation engine
    """

    advice = []

    if intake["carbs"] > DAILY_GOALS["carbs"] * 0.5:
        advice.append("Reduce carbs. Try a high-protein meal like grilled chicken salad.")

    if intake["fat"] > DAILY_GOALS["fat"] * 0.5:
        advice.append("Reduce fats. Consider steamed vegetables or lean protein.")

    if intake["protein"] < DAILY_GOALS["protein"] * 0.3:
        advice.append("Increase protein intake. Try eggs, tofu, or chicken.")

    if intake["calories"] > DAILY_GOALS["calories"] * 0.6:
        advice.append("You're consuming high calories. Keep next meal light.")

    if not advice:
        advice.append("Balanced intake so far. Maintain a healthy mix of macros.")

    return advice