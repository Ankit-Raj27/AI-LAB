from dotenv import load_dotenv
from google import genai
import time
from pydantic import BaseModel, Field, ValidationError

load_dotenv()
client = genai.Client(http_options={"retry_options": {"attempts": 1}})
MODEL = "gemini-3.5-flash-lite"
RETRYABLE = [429, 503]

class Job(BaseModel):
    is_job_post:bool
    company_name:str|None
    title:str|None
    cities: list[str] 
    remote : bool
    min_experience : int | None=Field(ge=0, le=40)
    min_salary_lakh_per_year: float | None
    max_salary_lakh_per_year : float | None
    
PROMPT = """Extract the job details from this post.

Rules:
- If the post is not offering a job, set is_job_post to false, cities to an empty list, remote to false, and every other field to null.
- Salaries are in lakh rupees per year. If the post gives a monthly salary, multiply it by 12 then convert it to lakhs. for example 40,000 per month is 4.8 lakhs.
- For city names, check if there exists any alternate name for it, for example write Mumbai instead of Bombay.

Post:
"""

def call_model(text:str, max_tries:int) -> str:
    for tries in range(max_tries):
        try:
            reply = client.interactions.create(
                model = MODEL,
                input = PROMPT + text,
                timeout = 60,
                generation_config = {"thinking_level":"low"},
                response_format = {
                    "type" : "text",
                    "mime_type" : "application/json",
                    "schema":Job.model_json_schema(),
                }
            )
            return reply.output_text
        except Exception as e:
            code = getattr(e,"status_code", None)
            print("API try", tries + 1, "failed:",  code)
            if tries >= max_tries - 1:
                raise
            if code not in RETRYABLE:
                raise
            time.sleep(2**tries)

def extract(text:str, max_tries:int=3) -> Job:
    for tries in range(max_tries):
        reply = call_model(text,max_tries)
        try:
            job = Job.model_validate_json(reply)
            return job
        except ValidationError:
            print("try", tries + 1, "gave a bad reply.")
            if tries >= max_tries - 1:
                raise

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
