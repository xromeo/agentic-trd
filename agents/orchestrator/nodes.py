from langchain_core.messages import SystemMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from schemas.agent_state import AgentState
from utils.logger import setup_logger
import os

logger = setup_logger(__name__)

# Initialize Gemini
# Note: Ensure GOOGLE_API_KEY is set in your environment variables
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)


def orchestrator_node(state: AgentState):
    """
    Decides the next step based on the current state.
    """
    messages = state["messages"]

    # System prompt to guide the orchestrator
    system_prompt = SystemMessage(
        content="""
    You are a Trade Orchestrator. Your goal is to coordinate trade execution.
    
    You have access to the following capabilities:
    1. Analyze Market: If you need market data or analysis.
    2. Execute Trade: If you have a clear decision and want to execute a trade.
    
    Based on the user's request and the current context, decide what to do next.
    If you need analysis, respond with 'ANALYZE'.
    If you are ready to execute, respond with 'EXECUTE'.
    If you need more information from the user, just ask.
    """
    )

    # We prepend the system prompt to the messages for the LLM call
    # In a real app, you might manage history differently
    response = llm.invoke([system_prompt] + messages)

    return {"messages": [response]}


def analyzer_node(state: AgentState):
    """
    Mock analyzer node. In a real scenario, this would call a Trend/Analysis agent.
    """
    logger.info("--- ANALYZER NODE ---")
    # Mock analysis result
    analysis_result = "Market analysis suggests a BULLISH trend for BTC/USD."

    return {
        "messages": [HumanMessage(content=f"Analysis Result: {analysis_result}")],
        "market_data": analysis_result,
    }


def executor_node(state: AgentState):
    """
    Mock executor node. In a real scenario, this would call an Execution agent.
    """
    logger.info("--- EXECUTOR NODE ---")
    # Mock execution
    execution_result = "Trade executed: BUY BTC/USD at Market Price."

    return {
        "messages": [HumanMessage(content=f"Execution Result: {execution_result}")],
        "execution_result": execution_result,
    }
