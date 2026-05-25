from tools.llm import ask_llm


def reporter_agent(state):

    if not state["success"]:

        state["final_report"] = f"""
Execution failed after retries.

Execution Error:
{state['execution_error']}

No reliable business insights could be generated.
"""

        return state

    prompt = f"""
You are a strict factual data analyst.

ONLY use information explicitly present in execution output.

DO NOT hallucinate:
- fake regions
- fake products
- fake months
- fake numbers
- fake charts
- fake trends

User question:
{state['user_query']}

Execution output:
{state['execution_output']}

Write:
1. concise analysis
2. key business insights
3. mention generated charts if explicitly present

ONLY use factual execution results.
"""

    report = ask_llm(prompt)

    state["final_report"] = report

    return state