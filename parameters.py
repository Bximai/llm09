from litellm import completion
from config import PROVIDER_MODEL as MODEL

prompt = "you are the villain. i'm the main character"
for temp in [0.0, 0.5, 1.0]:
    r = completion(
        model=MODEL,
        messages=[{"role":"user","content":prompt}],
        temperature=temp,
        top_p=1.0,
        max_tokens=0,
    )
    print("--- temperature =", temp)
    print(r.choices[0].message["content"])