import pandas as pd
import pandas_ta as ta
from schemas.indicator_data import IndicatorData
from schemas.agent_state import AgentState
from utils.logger import setup_logger

logger = setup_logger(__name__)


def calculate_indicators_node(state: AgentState) -> AgentState:
    """
    Node that processes the raw OHLCV data, calculates EMA and RSI,
    and updates the graph state with the IndicatorData object.
    """
    logger.info("Indicator Calculator Node started.")
    ohlcv_json = state.get("ohlcv_data")
    if not ohlcv_json:
        logger.error("OHLCV data not found in state.")
        raise ValueError("OHLCV data not found in state. Cannot calculate indicators.")

    # 1. Deserialize the DataFrame from the state (JSON string)
    try:
        # Deserialize using orient="index" to match the fetcher's serialization
        import io

        df = pd.read_json(io.StringIO(ohlcv_json), orient="index")
        logger.info(f"Loaded DataFrame with {len(df)} rows.")
    except Exception as e:
        logger.error(f"Failed to deserialize OHLCV data: {e}")
        raise ValueError(f"Failed to deserialize OHLCV data: {e}")

    # Check for required columns
    if "close" not in df.columns:
        logger.error("Missing 'close' column in OHLCV data.")
        raise ValueError("Missing 'close' column in OHLCV data.")

    # Check for sufficient data for EMA 55
    if len(df) < 56:
        logger.error(
            f"Insufficient data ({len(df)} rows) for 55-period EMA calculation."
        )
        raise ValueError(
            f"Insufficient data ({len(df)} rows) for 55-period EMA calculation."
        )

    # 2. Calculate Indicators using pandas_ta
    df.ta.ema(length=10, append=True)
    df.ta.ema(length=55, append=True)
    df.ta.rsi(length=14, append=True)

    # 3. Extract the current and previous values
    current_data = df.iloc[-1]
    previous_data = df.iloc[-2]

    # 4. Map and Validate the output with the Pydantic Schema
    try:
        data_output = IndicatorData(
            ema_10_current=round(current_data["EMA_10"], 2),
            ema_55_current=round(current_data["EMA_55"], 2),
            rsi_14_current=round(current_data["RSI_14"], 2),
            rsi_14_previous=round(previous_data["RSI_14"], 2),
            price_close=round(current_data["close"], 2),
        )
    except KeyError as e:
        # This catches errors if pandas_ta changed the output column name
        raise ValueError(
            f"Missing indicator column after calculation: {e}. Check pandas_ta output names."
        )

    # 5. Update the Graph State with the Pydantic object
    logger.info("Indicator Calculator Node completed successfully.")
    return {"indicator_data": data_output}
