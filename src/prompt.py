import json
from urllib.request import Request, urlopen


def build_prompt(question, chunks):
    context = "\n\n".join(f"[{c['source']}]\n{c['text']}" for c in chunks)
    return (
        "Answer using only the context below. "
        "If the answer is not there, say you don't know.\n\n"
        f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"
    )


def ask_llm(prompt):
    body = json.dumps({"model": "llama3.2", "prompt": prompt, "stream": False})
    request = Request(
        "http://localhost:11434/api/generate",
        data=body.encode(),
        headers={"Content-Type": "application/json"},
    )
    with urlopen(request, timeout=300) as response:
        return json.load(response)["response"]