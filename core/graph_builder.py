from langgraph.graph import StateGraph, END
from core.state import AgentState
from core.router import llm_router
from tools.cover_letter import generate_cover_letter
from tools.resume_refiner import generate_refined_resume
from tools.resume_ranker import rank_resume

def cover_letter_tool(state: AgentState):
    result = generate_cover_letter(state["job_description"], state["resume_file"])
    return {"result": result}

def refine_resume_tool(state: AgentState):
    result = generate_refined_resume(state["job_description"], state["resume_file"])
    return {"result": result}

def rank_resume_tool(state: AgentState):
    result = rank_resume(state["job_description"], state["resume_file"])
    return {"result": result}

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("router", llm_router)
    graph.add_node("cover_letter_tool", cover_letter_tool)
    graph.add_node("refine_resume_tool", refine_resume_tool)
    graph.add_node("rank_resume_tool", rank_resume_tool)

    graph.set_entry_point("router")

    # ✅ Conditional routing
    graph.add_conditional_edges(
        "router",
        # Router must return a key "next" in the state, like "cover_letter_tool"
        lambda state: state.get("next"),
        {
            "cover_letter_tool": "cover_letter_tool",
            "refine_resume_tool": "refine_resume_tool",
            "rank_resume_tool": "rank_resume_tool",
            None: END,  # fallback if router doesn't know
        },
    )

    graph.add_edge("cover_letter_tool", END)
    graph.add_edge("refine_resume_tool", END)
    graph.add_edge("rank_resume_tool", END)

    return graph.compile()
