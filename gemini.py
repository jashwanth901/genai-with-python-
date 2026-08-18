import os

api_key = os.getenv("GOOGLE_API_KEY")
from google import genai

client=genai.Client(api_key=api_key)

while True:
    question=input("you:")

    if question.lower=="exit":break

    response=client.models.generate_content(model="gemini-3.6-flash",contents=question)

    print("genai:",response.text)