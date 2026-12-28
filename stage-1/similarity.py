import math

def dot(a: list[float], b: list[float]) -> float:
    total = 0
    for x, y in zip(a, b):
        total += x * y
    return total

def length(a: list[float]) -> float:
    total = 0
    for x in a:
        total += x * x
    return math.sqrt(total)

def cosine(a: list[float], b: list[float]) -> float:
    top = dot(a, b)
    len_a = length(a)
    len_b = length(b)
    return top / (len_a * len_b)