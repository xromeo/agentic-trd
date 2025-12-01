import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.orchestrator.graph import create_graph


def test_graph_with_fetch():
    print("Testing LangGraph with OHLCV Fetch Node...")

    # Create empty initial state - fetch_ohlcv_node will populate it
    initial_state = {}

    app = create_graph()

    print("Invoking graph with fetch_ohlcv as entry point...")
    try:
        final_state = app.invoke(initial_state)

        print("\n--- Final State ---")
        if "ohlcv_data" in final_state:
            print("PASS: OHLCV Data fetched.")
        else:
            print("FAIL: OHLCV Data missing.")

        if "indicator_data" in final_state:
            print("PASS: Indicator Data present.")
            print(final_state["indicator_data"])
        else:
            print("FAIL: Indicator Data missing.")

        if "final_signal" in final_state:
            print("PASS: Final Signal present.")
            print(f"Action: {final_state['final_signal'].action}")
            print(f"Trend: {final_state['final_signal'].trend_condition}")
            print(f"Justification: {final_state['final_signal'].justification}")
        else:
            print("FAIL: Final Signal missing.")

    except Exception as e:
        print(f"FAIL: Graph execution failed: {e}")
        import traceback

        traceback.print_exc()


if __name__ == "__main__":
    test_graph_with_fetch()
