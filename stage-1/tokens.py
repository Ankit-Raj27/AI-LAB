import tiktoken

enc = tiktoken.get_encoding("o200k_base")
ids = enc.encode("Hi my name is Ankit.")
print(ids)
print([enc.decode([i]) for i in ids])