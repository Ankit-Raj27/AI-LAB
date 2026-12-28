import math
from similarity import dot

# [money-ness, water-ness]
the   = [0.0, 0.0]
bat     = [0.5, 0.5]
cave    = [0.9, 0.1]
cricket = [0.1, 0.9]

def softmax(scores:list[float]) -> list[float]:
    exps = [math.exp(s) for s in scores]
    return [e/sum(exps) for e in exps]

def attend(word: list[float], sentence:list[list[float]]) -> list[float]:
    scores = []
    for other in sentence:
        new = dot(word,other)
        scores.append(new)
    weights = softmax(scores)
    result = [0.0,0.0]
    for w, other in zip(weights,sentence):
        result[0] += w * other[0]
        result[1] += w * other[1]
    return [round(r,2) for r in result]
print(attend(bat, [the, cricket, bat]))  # [0.23, 0.54]
print(attend(bat, [the, cave, bat]))  