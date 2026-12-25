
import pandas as pd
from pathlib import Path
from typing import TypedDict
from difflib import SequenceMatcher
from langgraph.graph import StateGraph, START, END


# Define shared state
class AgentState(TypedDict, total=False):
    query: str
    records: list[dict]
    matched_question: str
    retrieved_answer: str
    similarity: float
    final_response: str


# Node 1: Load dataset
def load_dataset(state: AgentState):
    df = pd.read_csv("data/sample_dataset.csv")

    return {
        "records": df.to_dict(orient="records")
    }


# Node 2: Retrieve relevant information
def retrieve_information(state: AgentState):
    query = state["query"].lower()
    records = state["records"]

    best_match = max(
        records,
        key=lambda row: SequenceMatcher(
            None,
            query,
            row["question"].lower()
        ).ratio()
    )

    score = SequenceMatcher(
        None,
        query,
        best_match["question"].lower()
    ).ratio()

    return {
        "matched_question": best_match["question"],
        "retrieved_answer": best_match["answer"],
        "similarity": score
    }


# Node 3: Prepare final response
def prepare_response(state: AgentState):
    if state["similarity"] < 0.5:
        answer = "No sufficiently similar question found."
    else:
        answer = state["retrieved_answer"]

    return {"final_response": answer}


# Build LangGraph workflow
workflow = StateGraph(AgentState)

workflow.add_node("load_dataset", load_dataset)
workflow.add_node("retrieve_information", retrieve_information)
workflow.add_node("prepare_response", prepare_response)

workflow.add_edge(START, "load_dataset")
workflow.add_edge("load_dataset", "retrieve_information")
workflow.add_edge("retrieve_information", "prepare_response")
workflow.add_edge("prepare_response", END)

app = workflow.compile()


# Execute workflow
if __name__ == "__main__":

    initial_state = {
        "query": "What is machine learning?"
    }

    print("=== LANGGRAPH STATEFUL AGENT ===")

    final_state = {}

    # Print state after every node
    for step, state in enumerate(
        app.stream(initial_state, stream_mode="values")
    ):
        print(f"\n--- State Step {step} ---")

        for key, value in state.items():
            if key == "records":
                print(f"records: {len(value)} records loaded")
            else:
                print(f"{key}: {value}")

        final_state = state

    print("\n=== FINAL OUTPUT ===")
    print(final_state["final_response"])

    # Save results
    Path("results").mkdir(exist_ok=True)

    output = pd.DataFrame([{
        "query": final_state["query"],
        "matched_question": final_state["matched_question"],
        "similarity": final_state["similarity"],
        "answer": final_state["final_response"]
    }])

    output.to_csv(
        "results/week1_results.csv",
        index=False
    )

    print("\nResults saved successfully!")
