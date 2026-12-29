import time
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field, ValidationError

load_dotenv()
client = genai.Client(http_options={"retry_options": {"attempts": 1}})
MODEL = "gemini-helium"
RETRYABLE = [429, 503]


class Job(BaseModel):
    is_job_post: bool
    title: str | None
    company: str | None
    cities: list[str]
    remote: bool
    min_years: int | None = Field(ge=0, le=40)
    salary_min: int | None
    salary_max: int | None


def call_model(text: str, max_tries: int = 4) -> str:
    for attempt in range(max_tries):
        try:
            reply = client.interactions.create(
                model=MODEL,
                input="Extract the job details from this post:\n" + text,
                timeout=60,
                generation_config={"thinking_level": "low"},
                response_format={
                    "type": "text",
                    "mime_type": "application/json",
                    "schema": Job.model_json_schema(),
                },
            )
            return reply.output_text
        except Exception as e:
            code = getattr(e, "status_code", None)
            print("API try", attempt + 1, "failed: ", code)
            if attempt >= max_tries:
                raise
            if code not in RETRYABLE:
                raise
            time.sleep(2**attempt)


def extract(text: str, max_tries: int = 3) -> Job:
    for attempt in range(max_tries):
        reply_text = call_model(text)
        try:
            job = Job.model_validate_json(reply_text)
            return job
        except ValidationError:
            print("try", attempt + 1, "gave a bad reply.")
            # print("attempt is", attempt, "and max_trie is", max_tries)
            if attempt >= max_tries - 1:
                raise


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
