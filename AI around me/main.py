# A simple representation of how AI 'thinks' based on input
def ai_recommendation(user_mood):
    recommendations = {
        "happy": "Listen to Pharrell Williams - Happy!",
        "studious": "Playing Lofi Hip Hop Radio.",
        "energetic": "Let's play some upbeat Rock music!"
    }
    return recommendations.get(user_mood.lower(), "Here is a general playlist for you!")

mood = input("How are you feeling today? ")
print(f"AI Suggestion: {ai_recommendation(mood)}")