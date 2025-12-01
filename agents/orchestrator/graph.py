from langgraph.graph import StateGraph, END
from schemas.agent_state import AgentState
from agents.market_data.ohlcv_fetcher import fetch_ohlcv_node
from agents.indicator.indicator_calculator import calculate_indicators_node
from agents.strategist.technical_strategist import technical_strategist_node


def create_graph():
    """
    Creates the LangGraph workflow for the trading agent.
    """
    workflow = StateGraph(AgentState)

    # Add nodes
    workflow.add_node("fetch_ohlcv", fetch_ohlcv_node)
    workflow.add_node("indicator_calculator", calculate_indicators_node)
    workflow.add_node("technical_strategist", technical_strategist_node)

    # Define edges
    workflow.set_entry_point("fetch_ohlcv")
    workflow.add_edge("fetch_ohlcv", "indicator_calculator")
    workflow.add_edge("indicator_calculator", "technical_strategist")
    workflow.add_edge("technical_strategist", END)

    # Compile the graph
    app = workflow.compile()
    return app
