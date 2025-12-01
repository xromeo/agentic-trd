import sys
import os
import pandas as pd
import json

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.orchestrator.graph import create_graph


def test_graph_integration():
    print("Testing LangGraph Integration...")

    # Mock OHLCV Data (enough for EMA55)
    # Generate 60 rows of data
    data = {
        "close": [100 + i for i in range(60)],
        "open": [100 + i for i in range(60)],
        "high": [105 + i for i in range(60)],
        "low": [95 + i for i in range(60)],
        "volume": [1000 for _ in range(60)],
    }
    df = pd.DataFrame(data)
    ohlcv_json = df.to_json()

    initial_state = {"ohlcv_data": ohlcv_json}

    app = create_graph()

    print("Invoking graph...")
    try:
        final_state = app.invoke(initial_state)

        print("\n--- Final State ---")
        if "indicator_data" in final_state:
            print("PASS: Indicator Data present.")
            print(final_state["indicator_data"])
        else:
            print("FAIL: Indicator Data missing.")

        if "final_signal" in final_state:
            print("PASS: Final Signal present.")
            print(f"Action: {final_state['final_signal'].action}")
            print(f"Trend: {final_state['final_signal'].trend_condition}")
        else:
            print("FAIL: Final Signal missing.")

    except Exception as e:
        print(f"FAIL: Graph execution failed: {e}")


if __name__ == "__main__":
    test_graph_integration()
