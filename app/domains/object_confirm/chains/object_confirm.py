import openai

def call_llm(prompt: str) -> dict:
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return {"result": response["choices"][0]["message"]["content"]}
