from schemas.agent_state import AgentState
from trading.data_fetch import fetch_ohlcv_data
from utils.logger import setup_logger

logger = setup_logger(__name__)


def fetch_ohlcv_node(state: AgentState) -> AgentState:
    """
    Node that fetches OHLCV data using the data_fetch tool and updates
    the graph state by serializing the DataFrame to JSON.

    Configurable parameters from state:
    - symbol: Trading pair (default: 'BTC/USDT')
    - timeframe: Timeframe (default: '4h')
    - limit: Number of candles (default: 200)
    """
    # Read parameters from state with defaults
    symbol = state.get("symbol", "BTC/USDT")
    timeframe = state.get("timeframe", "4h")
    limit = state.get("limit", 200)

    logger.info(f"Fetching {limit} {timeframe} candles for {symbol}...")
    df = fetch_ohlcv_data(symbol=symbol, timeframe=timeframe, limit=limit)

    if df.empty:
        logger.error("OHLCV data fetch failed. Cannot proceed with analysis.")
        raise ValueError("Failed to fetch OHLCV data. DataFrame is empty.")

    # Serialize the DataFrame to JSON for storage in the LangGraph state
    ohlcv_json_string = df.to_json(orient="index")

    # Update the Graph State
    logger.info(f"Successfully fetched {len(df)} candles and serialized to state.")
    return {"ohlcv_data": ohlcv_json_string}
