import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.orchestrator.graph import create_graph


def test_graph_with_custom_params():
    print("=== Test 1: Custom Parameters ===")

    # Custom parameters
    initial_state = {"symbol": "ETH/USDT", "timeframe": "1h", "limit": 150}

    app = create_graph()

    try:
        final_state = app.invoke(initial_state)

        print("\n--- Results ---")
        if "final_signal" in final_state:
            print(f"✓ Signal: {final_state['final_signal'].action}")
            print(f"✓ Trend: {final_state['final_signal'].trend_condition}")
        else:
            print("✗ Final Signal missing.")

    except Exception as e:
        print(f"✗ Test failed: {e}")
        import traceback

        traceback.print_exc()


def test_graph_with_defaults():
    print("\n\n=== Test 2: Default Parameters ===")

    # Empty state - should use defaults
    initial_state = {}

    app = create_graph()

    try:
        final_state = app.invoke(initial_state)

        print("\n--- Results ---")
        if "final_signal" in final_state:
            print(f"✓ Signal: {final_state['final_signal'].action}")
            print(f"✓ Trend: {final_state['final_signal'].trend_condition}")
        else:
            print("✗ Final Signal missing.")

    except Exception as e:
        print(f"✗ Test failed: {e}")
        import traceback

        traceback.print_exc()


if __name__ == "__main__":
    test_graph_with_custom_params()
    test_graph_with_defaults()
