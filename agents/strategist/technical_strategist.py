import os

from dotenv import load_dotenv
from langchain.messages import HumanMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from schemas.indicator_data import IndicatorData
from schemas.technical_signal import TechnicalSignal
from schemas.agent_state import AgentState
from utils.logger import setup_logger

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
logger = setup_logger(__name__)

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", temperature=0, google_api_key=api_key
)


def technical_strategist_node(state: AgentState) -> AgentState:
    """
    Technical strategist node that takes the indicator data and returns a technical signal
    """
    logger.info("Technical Strategist Node started analysis.")

    data = state.get("indicator_data")
    if not data:
        raise ValueError("Indicator data not found in state.")

    logger.info(
        f"Input Data: EMA10={data.ema_10_current}, EMA55={data.ema_55_current}, RSI={data.rsi_14_current}"
    )

    system_prompt = """
    You are the Technical Strategist Agent. Your task is to analyze technical indicator data (EMA10, EMA55, RSI_current, RSI_previous) and produce a trading signal.

    -----------------------------------
    TREND CONDITION RULES (EMA)
    -----------------------------------
    - If EMA10 > EMA55 → trend_condition = "bullish"
    - If EMA10 < EMA55 → trend_condition = "bearish"
    - If EMA10 == EMA55 → trend_condition = "neutral"

    -----------------------------------
    RSI CONDITION RULES
    -----------------------------------
    RSI is evaluated using the current RSI value:
    - If RSI_current > 70 → rsi_condition = "overbought"
    - If RSI_current < 30 → rsi_condition = "oversold"
    - Otherwise → rsi_condition = "neutral"

    -----------------------------------
    ACTION RULES
    -----------------------------------
    Action must be one of: "buy", "sell", "hold".

    Mandatory signal rules:
    - If trend_condition = "bullish"
    AND RSI_previous < 30 AND RSI_current > 30
    → action = "buy"

    - If trend_condition = "bearish"
    AND RSI_previous > 70 AND RSI_current < 70
    → action = "sell"

    - If trend_condition = "neutral"
    → action = "hold"

    If no mandatory rule applies:
    - In bullish trend → default action = "hold"
    - In bearish trend → default action = "hold"

    The justification must briefly explain which indicators and rules triggered the chosen action.
    """

    user_message = (
        f"Analyze the following indicator data:\n"
        f"EMA10: {data.ema_10_current}\n"
        f"EMA55: {data.ema_55_current}\n"
        f"RSI_current: {data.rsi_14_current}\n"
        f"RSI_previous: {data.rsi_14_previous}\n"
        f"Close price: {data.price_close}\n "
        f"Apply the rules above to generate a trading signal."
    )

    structured_llm = model.with_structured_output(TechnicalSignal, method="tool_call")

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("user", user_message),
        ]
    )

    analysis_chain = prompt | structured_llm

    try:
        response = analysis_chain.invoke(
            {"messages": [HumanMessage(content=user_message)]}
        )
        logger.info("Technical Strategist Node completed analysis.")
        logger.info(f"Signal Generated: {response.action} ({response.trend_condition})")
        logger.info(f"Justification: {response.justification}")

        return {"final_signal": response}
    except Exception as e:
        logger.error(f"Error in technical strategist: {e}")
        raise ValueError(f"Error in technical strategist: {e}")
