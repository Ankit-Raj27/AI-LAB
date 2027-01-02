import time
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field, ValidationError

load_dotenv()
client = genai.Client(http_options={"retry_options": {"attempts": 1}})
MODEL = "gemini-3.5-flash-lite"
RETRYABLE = [429, 503]


class Job(BaseModel):
    is_job_post: bool
    title: str | None
    company: str | None
    cities: list[str]
    remote: bool
    min_years: int | None = Field(ge=0, le=40)
    salary_min_lakh_per_year: float | None
    salary_max_lakh_per_year: float | None

PROMPT = """Extract the job details from this post.

Rules:
- If the post is not offering a job, set is_job_post to false, cities to an empty list, remote to false, and every other field to null.
- Salaries are in lakh rupees per year. If the post gives a monthly salary, multiply it by 12 then convert it to lakhs. for example 40,000 per month is 4.8 lakhs.
- remote is true only if the post mentions remote or work from home. If the post says hybrid, remote is false. If the post doesn't mention remote work, set remote to false.
Post:
"""

def call_model(text:str, max_tries:int) -> str:
    for attempt in range(max_tries):
        try:
            reply = client.interactions.create(
                model = MODEL,
                input = PROMPT + text,
                timeout=60,
                generation_config={"thinking_level":"low"},
                response_format={
                "type":"text",
                "mime_type":"application/json",
                "schema":Job.model_json_schema(),
                },
            )
            return reply.output_text
        except Exception as e:
            code = getattr(e,"status_code",None)
            print("API try", attempt + 1, "failed:", code)
            if attempt >= max_tries -1:
                raise
            if code not in RETRYABLE:
                raise
            time.sleep(2**attempt)

def extract(text: str, max_tries: int = 3) -> Job:
    for attempt in range(max_tries):
        reply_text = call_model(text,max_tries)
        try:
            job = Job.model_validate_json(reply_text)
            job.cities = [normalize_city(city) for city in job.cities]
            return job
        except ValidationError:
            print("try", attempt + 1, "gave a bad reply.")
            if attempt >= max_tries - 1:
                raise

def normalize_city(city: str) -> str:
    city = city.strip().lower()
    if city in ["bombay", "mumbai"]:
        return "Mumbai"
    elif city in ["bangalore", "bengaluru"]:
        return "Bangalore"
    elif city in ["delhi", "new delhi"]:
        return "Delhi"
    elif city in ["kolkata", "calcutta"]:
        return "Kolkata"
    elif city in ["chennai", "madras"]:
        return "Chennai"
    else:
        return city.title()

if __name__ == "__main__":
    posts = [
        "I like mangoes",
        "React dev, Lumio, Bangalore. 3 yrs exp. 8-12 LPA",
        "Zentro hiring QA engineers in Pune and Delhi, 1+ yr",
        "Freshers welcome! Data analyst at Kavi Labs, remote",
        "Lumio needs a designer in Mumbai, 6 LPA",
    ]

    for post in posts:
        print(post)
        print(extract(post))
        print()
