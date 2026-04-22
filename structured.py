from openai import OpenAI
import instructor
from pydantic import BaseModel

# 1. Connect to Ollama (it speaks the OpenAI API format)
client = instructor.from_openai(
    OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama",
    ),
    mode=instructor.Mode.JSON,
)

# 2. Define exactly what shape you want back
class MovieReview(BaseModel):
    title: str
    sentiment: str    # "positive", "negative", or "neutral"
    score: int        # 1 to 10
    summary: str

# 3. Send your prompt — Instructor forces the output to match your schema
print("Asking Mistral to review Inception...")

review = client.chat.completions.create(
    model="mistral",
    messages=[
        {"role": "user", "content": "Give me a review of the movie Inception"}
    ],
    response_model=MovieReview,
)

# 4. Print each field cleanly
print(f"\nTitle:     {review.title}")
print(f"Sentiment: {review.sentiment}")
print(f"Score:     {review.score}/10")
print(f"Summary:   {review.summary}")
print("\nPhase 3 complete!")