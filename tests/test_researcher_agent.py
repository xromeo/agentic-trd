import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.researcher import researcher_node


def test_researcher_agent():
    print("Testing Researcher Agent...")

    # Test Case 1: Bullish News
    bullish_news = """
    The economy is booming. Unemployment is at record lows and inflation has stabilized.
    Tech stocks are rallying as major companies report earnings above expectations.
    Global markets are showing strong signs of recovery.
    """
    print("\n--- Test Case 1: Bullish News ---")
    try:
        result = researcher_node(bullish_news)
        print(f"Risk Level: {result.risk_level}")
        print(f"Risk Score: {result.risk_score}")
        print(f"Summary: {result.sentiment_summary}")
        print(f"Justification: {result.justification}")

        if result.risk_score < 4.0:
            print("PASS: Low risk detected for bullish news.")
        else:
            print("FAIL: Risk score too high for bullish news.")

    except Exception as e:
        print(f"FAIL: Error during execution: {e}")

    # Test Case 2: Bearish News
    bearish_news = """
    Market crash imminent? Analysts predict a major downturn as geopolitical tensions rise.
    Inflation is spiraling out of control, and central banks are expected to hike rates aggressively.
    Supply chain disruptions are causing massive delays and shortages.
    """
    print("\n--- Test Case 2: Bearish News ---")
    try:
        result = researcher_node(bearish_news)
        print(f"Risk Level: {result.risk_level}")
        print(f"Risk Score: {result.risk_score}")
        print(f"Summary: {result.sentiment_summary}")
        print(f"Justification: {result.justification}")

        if result.risk_score > 6.0:
            print("PASS: High risk detected for bearish news.")
        else:
            print("FAIL: Risk score too low for bearish news.")

    except Exception as e:
        print(f"FAIL: Error during execution: {e}")


if __name__ == "__main__":
    test_researcher_agent()
