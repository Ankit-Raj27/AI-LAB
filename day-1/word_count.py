def counts(lines:list[str]) -> dict[str,int]:
    count = {}
    for line in lines:
        for word in line.lower().split():
             count[word] = count.get(word, 0) +1
    return count

def total(lines:list[str], n:int) -> dict[tuple[str, int]]:
    count = counts(lines)
    ranked = sorted(count.items(), key=lambda item:item[-1], reverse=True)
    return ranked[:n]
try:
    with open("tedst.text", encoding="utf-8") as res:
        lines = res.readlines()
        print(total(lines,10))  
except FileNotFoundError:
    print("Not found")
