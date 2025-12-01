
from pydantic import BaseModel, Field

class IndicatorData(BaseModel):
    ema_10_current: float = Field(description="Current EMA 10 value")
    ema_55_current: float = Field(description="Current EMA 55 value")
    
    rsi_14_current: float = Field(description="Current RSI 14 value")
    rsi_14_previous: float = Field(description="Previous RSI 14 value")

    price_close: float = Field(description="Current close price")