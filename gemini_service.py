import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

def generate_response(user_input):

    try:

        completion = client.chat.completions.create(

            model="openrouter/free",

            messages=[
                {
                    "role": "system",
                    "content": "You are a professional Financial Advisor chatbot. Give simple financial guidance."
                },
                {
                    "role": "user",
                    "content": user_input
                }
            ]
        )

        return completion.choices[0].message.content

    except Exception as e:

        return f"ERROR: {str(e)}"