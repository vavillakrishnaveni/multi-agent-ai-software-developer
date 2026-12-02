
from typing import TypedDict, Optional

from langgraph.graph import StateGraph, END


class DevelopmentState(TypedDict):

    requirement: str
    plan: str
    files: dict
    saved_files: list
    review: dict
    test_files: list
    status: str
    cycle: int
    execute_tests: bool
    test_result: Optional[dict]


def create_workflow(planner, developer, reviewer, tester, max_cycles):

    workflow = StateGraph(DevelopmentState)

    # 1. Planner Agent
    def planning_node(state):

        print("\n========== PLANNER AGENT ==========")

        plan = planner.create_plan(state["requirement"])

        return {
            "plan": plan,
            "cycle": 0
        }

    # 2. Developer Agent
    def development_node(state):

        print("\n========== DEVELOPER AGENT ==========")

        development_context = state["plan"]

        previous_review = state.get("review")

        if previous_review and not previous_review["approved"]:

            development_context = f"""
ORIGINAL PLAN:
{state['plan']}

PREVIOUS GENERATED FILES:
{state['files']}

REVIEW FEEDBACK:
{previous_review['review']}

Revise the complete project using this feedback.
Return all required project files.
"""

        development_result = developer.generate_code(
            development_context
        )

        return {
            "files": development_result["files"],
            "saved_files": development_result["saved_files"]
        }

    # 3. Reviewer Agent
    def review_node(state):

        print("\n========== REVIEWER AGENT ==========")

        review_result = reviewer.review_code(state["files"])

        return {
            "review": review_result,
            "cycle": state["cycle"] + 1
        }

    # 4. Tester Agent
    def testing_node(state):

        print("\n========== TESTER AGENT ==========")

        test_files = tester.generate_tests(state["files"])

        test_result = None

        if state["execute_tests"]:
            test_result = tester.run_tests()

        return {
            "test_files": test_files,
            "test_result": test_result,
            "status": "COMPLETED"
        }

    # Conditional routing after code review
    def route_after_review(state):

        if state["review"]["approved"]:
            return "test"

        if state["cycle"] < max_cycles:
            return "revise"

        return "failed"

    # Register agent nodes
    workflow.add_node("planner", planning_node)
    workflow.add_node("developer", development_node)
    workflow.add_node("reviewer", review_node)
    workflow.add_node("tester", testing_node)

    # Connect the workflow
    workflow.set_entry_point("planner")

    workflow.add_edge("planner", "developer")
    workflow.add_edge("developer", "reviewer")

    workflow.add_conditional_edges(
        "reviewer",
        route_after_review,
        {
            "revise": "developer",
            "test": "tester",
            "failed": END
        }
    )

    workflow.add_edge("tester", END)

    return workflow.compile()
