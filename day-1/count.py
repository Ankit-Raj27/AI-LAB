def counts(lines : list[str]) -> dict[str,int]:
    count = {}
    for line in lines:
        for word in line.lower().split():
            count[word] = count.get(word, 0) + 1
    return count

def total(lines:list[str], n:int) -> dict[tuple[str,int]]:
    count = counts(lines)
    ranked = sorted(count.items(), key=lambda item:item[-1],reverse=True )
    return ranked[:n]

test = {"hello":1}
print(test.get("hello", 0))
print(total(["Hello world", "hello"], 1))
