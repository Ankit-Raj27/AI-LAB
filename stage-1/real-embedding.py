from sentence_transformers import SentenceTransformer
from similarity import cosine

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

pairs = [
    ("I love this", "I hate this"),
    ("I love this", "This is wonderful"),
    ("I love this", "The train leaves at 9"),
    ("How do I reset my password?", "I forgot my login details"),
]

for a,b in pairs:
    vectors = model.encode([a,b])
    score = cosine(vectors[0], vectors[1])
    print(round(score,2))

