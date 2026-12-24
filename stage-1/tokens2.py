import tiktoken
enc = tiktoken.get_encoding("cl100k_base")

def compare(texts: list[str]) -> None:
    for text in texts:
        chars = len(text)
        words = len(text.split())
        tokens = len(enc.encode(text))
        ratio = round(tokens / chars, 2)
        print(f"{chars} chars | {words} words | {tokens} tokens | {text} | {ratio}")

compare([
    "The weather is very nice today",
      "आज मौसम बहुत अच्छा है",
    "for (let i = 0; i < 10; i++) { console.log(i); }",
    '{"name": "Ankit", "city": "Bangalore", "age": 24}',
    "strawberry", ])
