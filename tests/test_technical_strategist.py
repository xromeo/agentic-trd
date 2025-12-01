import pytest
from schemas.indicator_data import IndicatorData
from schemas.technical_signal import TechnicalSignal
from agents.strategist.technical_strategist import technical_strategist_node

# NOTE: These tests make REAL API calls to Gemini.
# Ensure GOOGLE_API_KEY is set in your .env file.
# This avoids using mocks as requested.


def test_technical_strategist_bullish_integration():
    """
    Integration test for a clear bullish scenario.
    Expects: Action='buy', Trend='bullish'
    """
    # Arrange: EMA10 > EMA55 (Bullish), RSI crossing 30 upwards
    data = IndicatorData(
        ema_10_current=105.0,
        ema_55_current=100.0,
        rsi_14_current=60.0,
        rsi_14_previous=25.0,
        price_close=110.0,
    )

    # Act
    result = technical_strategist_node(data)

    # Assert
    assert isinstance(result, TechnicalSignal)
    assert result.action == "buy"
    assert result.trend_condition == "bullish"
    # We check that justification is present, but not its exact content
    assert len(result.justification) > 0


def test_technical_strategist_bearish_integration():
    """
    Integration test for a clear bearish scenario.
    Expects: Action='sell', Trend='bearish'
    """
    # Arrange: EMA10 < EMA55 (Bearish), RSI crossing 70 downwards
    data = IndicatorData(
        ema_10_current=90.0,
        ema_55_current=100.0,
        rsi_14_current=20.0,
        rsi_14_previous=75.0,
        price_close=85.0,
    )

    # Act
    result = technical_strategist_node(data)

    # Assert
    assert isinstance(result, TechnicalSignal)
    assert result.action == "sell"
    assert result.trend_condition == "bearish"


def test_technical_strategist_neutral_integration():
    """
    Integration test for a neutral/hold scenario.
    Expects: Action='hold'
    """
    # Arrange: EMA10 == EMA55 (Neutral), RSI Neutral
    data = IndicatorData(
        ema_10_current=100.0,
        ema_55_current=100.0,
        rsi_14_current=50.0,
        rsi_14_previous=50.0,
        price_close=100.0,
    )

    # Act
    result = technical_strategist_node(data)

    # Assert
    assert isinstance(result, TechnicalSignal)
    assert result.action == "hold"
