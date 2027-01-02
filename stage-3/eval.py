import json
from pathlib import Path
import sys

HERE = Path(__file__).parent
sys.path.append(str(HERE.parent / "stage-3"))

from extractor import extract
from cases import cases

CACHE = HERE / "replies_1.json"
replies = json.loads(CACHE.read_text(encoding = "utf-8")) if CACHE.exists() else {}


def reply(post):
    if post not in replies:
        replies[post] = extract(post).model_dump()
        CACHE.write_text(json.dumps(replies,indent=2), encoding="utf-8")
    return replies[post]

FIELDS = [
    "is_job_post",
    "cities",
    "remote",
    "min_years",
    "salary_min_lakh_per_year",
    "salary_max_lakh_per_year",
]

count = {field:0 for field in FIELDS}

for case in cases:
    expected = case["expected"]
    got = reply(case["post"])
    for field in FIELDS:
        if got[field] == expected[field]:
            count[field] += 1
        else:
            print("WRONG",field, "|expected:", expected[field], "|got:", got[field], "|", case["post"])
    
for field in FIELDS:
    print(f"{field}: {count[field]}/{len(cases)}")