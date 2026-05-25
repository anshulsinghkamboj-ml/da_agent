from tools.llm import ask_llm


def debugger_agent(state):

    prompt = f"""
You are an elite Python debugging expert.

The previously generated code FAILED.

YOUR TASK:
Fix the code completely so it executes successfully.

ORIGINAL USER REQUEST:
{state['user_query']}

FAILED CODE:
{state['generated_code']}

STDOUT:
{state['execution_output']}

STDERR:
{state['execution_error']}

STRICT RULES:
- Return ONLY executable Python code
- No markdown
- No explanations
- No triple backticks
- No plain English outside print()

IMPORTANT:
ALL insights MUST use print().

IMPORTANT DEBUG RULES:

1.
If dataframe already uses:
df.set_index('date')

then NEVER use:
on='date'

inside resample().

CORRECT:
df.resample('ME')['sales'].sum()

WRONG:
df.resample('ME', on='date')['sales'].sum()

2.
Use:
'ME'

NOT:
'M'

3.
Ensure valid Python syntax.

4.
Ensure charts save correctly.

ALLOWED IMPORTS:
- pandas
- numpy
- matplotlib.pyplot
- seaborn

FORBIDDEN IMPORTS:
- os
- sys
- subprocess
- socket
- pathlib
- shutil
- requests

IMPORTANT:
Use:

import matplotlib
matplotlib.use("Agg")

before pyplot import.

DATASET PATH:
'/workspace/data/sales.csv'

SAVE CHARTS INSIDE:
'/workspace/outputs/'

Use filenames:
- monthly_sales_trend.png
- sales_by_region.png
- profit_by_product.png
"""

    fixed_code = ask_llm(prompt)

    fixed_code = fixed_code.replace("```python", "")
    fixed_code = fixed_code.replace("```", "")

    state["generated_code"] = fixed_code.strip()

    state["retry_count"] += 1

    return state