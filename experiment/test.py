
import json
from llama_cpp import Llama

llm = Llama(
    model_path=r"C:\Users\jhill24\AppData\Roaming\Fortis\models\Llama-3.1-8B-Instruct-Q3_K_M.gguf",
    n_ctx=4096,
    n_gpu_layers=-1,
    verbose=False,
)

import re
from urllib.parse import urlparse

def scan_url(url):
    print(f"\n[TOOL CALLED] scan_url({url})")

    # Basic URL validation
    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        return {"error": "Invalid URL"}

    # Placeholder for your actual scanning logic
    return {
        "url": url,
        "status": "ready_to_scan"
    }

tools = {
    "scan_url": scan_url
}


def run_agent(user_input):
    prompt = f"""
You are a helpful assistant with access to this tool:

scan_url(url): Scans a supplied URL.

Rules:
- Only call scan_url if the user explicitly asks to scan,
  inspect, check, or analyse a URL.
- Only call it if the user actually provides a URL.
- Never invent, assume, or substitute a URL.
- If no URL is provided, respond normally.
- When calling the tool, return ONLY JSON in this format:
  {{"name":"scan_url","parameters":{{"url":"ACTUAL_URL_HERE"}}}}

User: {user_input}
"""

    response = llm.create_chat_completion(
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    answer = response["choices"][0]["message"]["content"]
    print(response)
    try:
        request = json.loads(answer)
        tool = tools[request["name"]]
        result = tool(**request["parameters"])
        print(result)
        # Ask the model to explain the result
        followup = llm.create_chat_completion(
            messages=[{
                "role": "user",
                "content": f"The tool returned {result}. Answer the original request: {user_input}"
            }],
            temperature=0,
        )

        return followup["choices"][0]["message"]["content"]

    except (json.JSONDecodeError, KeyError, TypeError):
        return answer


while True:
    user_input = input("\nYou: ")

    if user_input.lower() in ("exit", "quit"):
        break

    print("\nAgent:", run_agent(user_input))
