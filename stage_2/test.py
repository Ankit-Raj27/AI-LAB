cases = [
    {"post": "React dev, Lumio, 8-12 LPA",   "expected": (8, 12),      "got": (8, 12)},
    {"post": "Designer, Lumio, 6 LPA",       "expected": (6, 6),       "got": (16, 16)},
    {"post": "QA engineer, Zentro, 1+ yr",   "expected": (None, None), "got": (None, None)},
]

correct = 0

for case in cases:
    ...  # 1. if this case's "got" equals its "expected", add 1 to correct
    if case["got"] == case["expected"]:
        correct += 1
    else:
        print("WRONG")
    ...  # 2. otherwise, print "WRONG:", then the post, expected and got

print(f"score: {correct}/{len(cases)}")