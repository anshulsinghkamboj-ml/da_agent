from tools.llm import ask_llm

def planner_agent(state):

    prompt = f"""
You are a senior data analyst.

Dataset exploration:

{state['exploration_results']}

User question:
{state['user_query']}

Create a SHORT step-by-step analysis plan.

Return as numbered steps only.
"""

    plan = ask_llm(prompt)

    state["plan"] = plan.split("\n")

    return state