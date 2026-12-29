from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()
client = genai.Client()
MODEL = "gemini-helium"

class Job(BaseModel):
    title:str
    company:str
    city:str
    min_years:int
    salary_lakh: int | None

def extract(post:str) -> Job:
    reply = client.interactions.create(
        model = MODEL,
        input="Extract the job details from this post:\n" + post,
        timeout=60,
        generation_config={"thinking_level":"low"},
        response_format={
            "type":"text",
            "mime_type":"application/json",
            "schema":Job.model_json_schema(),
        },
    )
    print(reply.output_text)
    return Job.model_validate_json(reply.output_text)
post = """hiring!! Backend dev @ Zentro (Pune office)
need 2+ yrs with node. good pay, DM me"""

Job = extract(post)
print(Job.city)