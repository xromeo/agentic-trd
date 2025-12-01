import os
from dotenv import load_dotenv
from langchain.messages import HumanMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from schemas.risk_analysis import RiskAnalysis
from utils.logger import setup_logger

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
logger = setup_logger(__name__)

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", temperature=0, google_api_key=api_key
)


def researcher_node(news_data: str) -> RiskAnalysis:
    """
    Researcher node that analyzes news/sentiment data and returns a risk analysis.
    """
    logger.info("Researcher Node started analysis.")
    logger.info(f"Input Data length: {len(news_data)} chars")

    system_prompt = """
    You are the Researcher Agent (Risk Assessor). Your task is to analyze external data (news, market sentiment, global events) and produce a risk metric.

    Your goal is to assess the EXTERNAL INTEGRITY and RISK associated with the current market environment based on the provided text.

    You must output a structured RiskAnalysis object containing:
    - risk_score: A float from 0.0 (Safe/Bullish environment) to 10.0 (Extreme Risk/Crash imminent).
    - risk_level: One of "low", "medium", "high", "critical".
    - sentiment_summary: A concise summary of the general sentiment found in the text.
    - justification: A brief explanation of why you assigned this risk score.

    GUIDELINES:
    - Positive/Bullish news -> Lower risk score.
    - Negative/Bearish/Uncertainty news -> Higher risk score.
    - "Low" risk (0-3): Good news, stability, growth.
    - "Medium" risk (3-6): Mixed signals, minor uncertainty.
    - "High" risk (6-8): Bad news, fear, volatility.
    - "Critical" risk (8-10): Crisis, crash, panic.
    """

    user_message = f"Analyze the following market news/sentiment data:\n\n{news_data}"

    structured_llm = model.with_structured_output(RiskAnalysis, method="tool_call")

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
        logger.info("Researcher Node completed analysis.")
        logger.info(
            f"Risk Assessment: {response.risk_level} (Score: {response.risk_score})"
        )

        return response
    except Exception as e:
        logger.error(f"Error in researcher node: {e}")
        raise ValueError(f"Error in researcher node: {e}")
