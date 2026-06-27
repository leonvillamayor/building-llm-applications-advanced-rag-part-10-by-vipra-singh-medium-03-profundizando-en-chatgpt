from openai import OpenAI

client = OpenAI()
resp = client.chat.completions.create(
    model="gpt-4o-mini",
    temperature=0.0,
    seed=42,
    response_format={"type": "json_object"},
    messages=[
        {"role": "system", "content": "Responde SOLO con el contexto. Si no está, di 'no sé'."},
        {"role": "user", "content": f"Contexto:\n{ctx}\n\nPregunta: {query}"},
    ],
)