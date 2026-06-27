import time, tiktoken
from openai import OpenAI

client = OpenAI()
models = ["gpt-4o-mini", "gpt-4o"]

for m in models:
    t0 = time.perf_counter()
    r = client.chat.completions.create(
        model=m,
        messages=[{"role": "user", "content": q}],
        temperature=0,
    )
    latency = time.perf_counter() - t0
    tokens_in = r.usage.prompt_tokens
    tokens_out = r.usage.completion_tokens
    cost = (tokens_in * 0.15 + tokens_out * 0.60) / 1e6  # ejemplo gpt-4o-mini
    print(f"{m}: {latency:.2f}s | in={tokens_in} out={tokens_out} | ${cost:.5f}")