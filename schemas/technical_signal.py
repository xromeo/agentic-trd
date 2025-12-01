from pydantic import BaseModel, Field
from typing import Literal


class TechnicalSignal(BaseModel):
    """Output of the technical strategist"""

    action: Literal["buy", "sell", "hold"] = Field(description="Action to take")
    trend_condition: Literal["bullish", "bearish", "neutral"] = Field(
        description="Trend condition of the market (EMA10 vs EMA55)"
    )
    rsi_condition: Literal["overbought", "oversold", "neutral"] = Field(
        description="RSI condition of the market (RSI14)"
    )
    justification: str = Field(description="LLM Justification for the action based on the indicators ")
