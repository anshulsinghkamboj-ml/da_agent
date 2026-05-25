from graphs.analyst_graph import graph

query = input("Ask question about dataset: ")

initial_state = {

    "user_query": query,

    "exploration_results": "",

    "plan": [],

    "generated_code": "",

    "execution_output": "",

    "execution_error": "",

    "execution_warnings": "",

    "final_report": "",

    "retry_count": 0,

    "success": False
}

result = graph.invoke(initial_state)

print("\n=========== GENERATED CODE ===========\n")

print(result["generated_code"])

print("\n=========== FINAL REPORT ===========\n")

print(result["final_report"])

print("\n=========== EXECUTION OUTPUT ===========\n")

print(result["execution_output"])

if result["execution_warnings"]:

    print("\n=========== EXECUTION WARNINGS ===========\n")

    print(result["execution_warnings"])

if result["execution_error"]:

    print("\n=========== EXECUTION ERRORS ===========\n")

    print(result["execution_error"])