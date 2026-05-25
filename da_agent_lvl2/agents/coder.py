from tools.llm import ask_llm


def coder_agent(state):

    prompt = f"""
You are an expert Python data analyst.

Dataset exploration:
{state['exploration_results']}

CRITICAL:
Use ONLY these exact dataset columns:
- date
- product
- region
- sales
- profit

DO NOT use:
- Sales
- Profit
- Product
- Region
- Cost
- Profit_Margin

Column names are CASE SENSITIVE.

User question:
{state['user_query']}

Write ONLY executable Python code.

STRICT RULES:

ALLOWED IMPORTS:
- pandas
- matplotlib.pyplot
- seaborn
- numpy

FORBIDDEN IMPORTS:
- subprocess
- os
- sys
- socket
- shutil
- pathlib
- requests

IMPORTANT:
Use:

import matplotlib
matplotlib.use("Agg")

before pyplot import.

IMPORTANT:
For pandas resampling use:
'ME'

NOT:
'M'

IMPORTANT:
ALL insights MUST use print().

IMPORTANT:
Save charts inside:
'/workspace/outputs/'

Use descriptive filenames.

OUTPUT RULES:
- Return ONLY executable Python code
- No markdown
- No explanations
- No triple backticks
- No plain English outside print()

IMPORTANT:
Do NOT invent fallback columns.
Do NOT create dummy columns.
Do NOT add defensive placeholder logic.
Assume dataset schema is correct.
"""

    code = ask_llm(prompt)

    code = code.replace("```python", "")
    code = code.replace("```", "")

    state["generated_code"] = code.strip()

    return state