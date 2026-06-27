import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o-mini")
ids = enc.encode("Retrieval-Augmented Generation mitiga alucinaciones.")
print(ids)
print(len(enc.encode("Retrieval-Augmented Generation mitiga alucinaciones.")))
# -> una secuencia de ~7-9 ids, mucho menor que el número de caracteres