from typing import TypedDict, List


class AnalystState(TypedDict):

    user_query: str

    exploration_results: str

    plan: List[str]

    generated_code: str

    execution_output: str

    execution_error: str

    execution_warnings: str

    final_report: str

    retry_count: int

    success: bool