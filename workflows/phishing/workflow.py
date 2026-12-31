import json
import logging
import time

from engine.llama_engine import get_model
from workflows.phishing import prompts
from workflows.phishing.agent import Agent, Email
from workflows.phishing.tools import TOOLS

logger = logging.getLogger(__name__)




# def run_agent(user_input):
#     prompt = f"""a
#     You are a helpful assistant with access to this tool:

#     scan_url(url): Scans a supplied URL.

#     Rules:
#     1. Only call scan_url if the user explicitly asks to scan, inspect, check, or analyse a URL.
#     2. Only call scan_url if the user actually provides a URL.
#     3. NEVER invent, assume, or substitute a URL.
#     4. If no URL is provided, respond normally.
#     5. When calling the tool, return ONLY JSON in this format:
#     {{"name":"scan_url","parameters":{{"url":"ACTUAL_URL_HERE"}}}}

#     User Input: {user_input}
#     """


#     llm = get_model()

#     response = llm.create_chat_completion(
#         messages=[{"role": "user", "content": prompt}],
#         temperature=0,
#     )

#     # Docs: https://llama-cpp-python.readthedocs.io/en/latest/api-reference/#llama_cpp.llama_types.ChatCompletionResponseMessage
#     answer = response["choices"][0]["message"]["content"]
#     # Strip markdown if present
#     answer.strip().removeprefix("```json").removesuffix("```").strip()

#     try:
#         request = json.loads(answer)
#         tool = TOOLS[request["name"]]["function"]
#         result = tool(**request["parameters"])

#         explanation = llm.create_chat_completion(
#             messages=[
#                 {
#                     "role": "user",
#                     "content": f"The tool returned {result}. Explain how the answer was derived based on the user's input: {user_input}",
#                 }
#             ],
#             temperature=0,
#         )

#         return explanation["choices"][0]["message"]["content"]
#     except json.JSONDecodeError:
#         return answer


async def run_phishing_workflow(
    engagement_id: str,
    message: str,
    history: list,
) -> str:
    """
    Temporary stub workflow for the phishign enhancement.
    """
    email = [Email(body=prompts.SUSPICIOUS_EMAIL)]
    agent = Agent(emails=email)

    start = time.perf_counter()
    reports = agent.run()
    end = time.perf_counter()
    
    print(f"Agent execution time: {end-start:.2f} seconds")
    return reports[0]
