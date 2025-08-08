import openai
import os
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

class AITravelAssistant:
    def generate_itinerary(self, destination):
        prompt = f"""
        Create a detailed day-by-day travel itinerary for {destination.city}, {destination.country}
        from {destination.start_date} to {destination.end_date}.
        Budget: {destination.budget} USD.
        Activities: {', '.join(destination.activities)}.
        """
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response['choices'][0]['message']['content']

    def generate_budget_tips(self, destination):
        prompt = f"""
        Provide travel budget-saving tips for a trip to {destination.city}, {destination.country}
        with a budget of {destination.budget} USD.
        """
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response['choices'][0]['message']['content']