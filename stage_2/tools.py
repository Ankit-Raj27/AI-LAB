from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(http_options ={"retry_options": {"attempts": 1}})
MODEL = "gemini-3.5-flash-lite"

SALARIES = {"Zentro": 14, "Lumio": 10}


def get_salary(company: str) -> str:
    if company in SALARIES:
        return f"{SALARIES[company]} lakh per year"
    else:
        return "Not found"

tools = [
    {
        "type": "function",
        "name": "get_salary",
        "description": "Get the average yearly salary at a company, in lakh rupees.",
        "parameters": {
            "type": "object",
            "properties": {"company": {"type": "string"}},
            "required": ["company"],
        },
    }
]
question = "How much does Zentro pay?"
first = client.interactions.create(
    model=MODEL, input=question, tools=tools
)
used_tool = False

for step in first.steps:
    if step.type == "function_call":
        used_tool=True
        print("model asks for:", step.name,step.arguments)
        result = get_salary(step.arguments["company"])
        
        final = client.interactions.create(
            model=MODEL,
            previous_interaction_id=first.id,
            tools=tools,
            input=[
                {
                    "type": "function_result",
                    "name": step.name,
                    "call_id": step.id,
                    "result": [{"type": "text", "text": result}],
                }
            ],
        )
        print(final.output_text)

if not used_tool:
    print(first.output_text)
