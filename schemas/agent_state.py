from typing import TypedDict, Optional, Any
from schemas.indicator_data import IndicatorData


class AgentState(TypedDict):
    """The required state keys for this node."""

    # Market data configuration
    symbol: Optional[str]  # Trading pair (e.g., 'BTC/USDT')
    timeframe: Optional[str]  # Timeframe (e.g., '4h', '1d')
    limit: Optional[int]  # Number of candles to fetch

    # Data flow
    ohlcv_data: Optional[str]  # Input from the previous node (fetch_ohlcv_node)
    indicator_data: Optional[
        IndicatorData
    ]  # Output to the next node (technical_strategist_node)
    final_signal: Optional[Any]
    risk_factor: Optional[float]
