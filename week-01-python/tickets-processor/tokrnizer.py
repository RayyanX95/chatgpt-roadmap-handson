import tiktoken

encoder = tiktoken.get_encoding("o200k_base")

prompts = [
    "Explain machine learning.",
    "Explain machine learning with examples.",
    "اشرح لي مفهوم تعلم الآلة بطريقة بسيطة",
]

for prompt in prompts:
    tokens = encoder.encode(prompt)

    print(
        {
            "text": prompt,
            "characters": len(prompt),
            "tokens": len(tokens),
            "token_ids": tokens,
        }
    )
