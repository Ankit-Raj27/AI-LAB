import math
import random

scores = {"sunny": 4, "rainy": 3, "purple": 1}

def softmax(scores:dict[str,float], temp:float) -> dict[str,float]:
    exps = {t:math.exp(s/temp) for t,s in scores.items()}
    total = sum(exps.values())
    return {t:e/total for t,e in exps.items()}

def sample_many(temp : float, n:int ) -> dict[str,int]:
    probs = softmax(scores,temp)
    words = list(probs)
    weights = list(probs.values())
    count = {}

    for _ in range(n):
        pick = random.choices(words, weights=weights)[0]        
        count[pick] = count.get(pick,0) + 1
    return count

for temp in [.5, 1, 2]:
    print(temp, sample_many(temp,1000))