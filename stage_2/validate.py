from pydantic import BaseModel,Field, ValidationError

class Job(BaseModel):
    title: str
    company: str
    city: str
    min_years: int = Field(ge=0, le=40)
    salary_lakh: int | None

replies = [
    '{"title": "Backend dev", "company": "Zentro", "city": "Pune", "min_years": 2, "salary_lakh": null}',
    '{"title": "Backend dev", "company": "Zentro", "city": "Pu',
    '{"title": "Backend dev", "company": "Zentro", "city": "Pune", "min_years": "two", "salary_lakh": null}',
    '{"title": "Backend dev", "company": "Zentro", "city": "Pune", "min_years": 200, "salary_lakh": null}',
]

for text in replies:
    try:
        job = Job.model_validate_json(text)
        if job:
            print("OK", job.min_years)
    except ValidationError:
        print("BAD")

def get_job(replies:list, max_tries:int = 3) -> Job:
    for attempt in range(max_tries):
        text = replies.pop(0)
        try:
            job = Job.model_validate_json(text)
            return job
        except ValidationError:
            print("try", attempt+1, "gave a bad reply")
            print("attempt is", attempt, "and max_tries is", max_tries)
            if attempt >= max_tries-1:
                raise
            
bad = '{"title": "Backend dev", "comp'
good = '{"title": "Backend dev", "company": "Zentro", "city": "Pune", "min_years": 2, "salary_lakh": null}'
print(get_job([bad, bad, bad]))

# correct hai