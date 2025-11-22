import requests

base_url = "http://127.0.0.1:8000"

def test_operation(op, x, y):
    try:
        response = requests.post(f"{base_url}/{op}", json={"x": x, "y": y})
        if response.status_code == 200:
            print(f"{op}({x}, {y}) = {response.json()['result']}")
        else:
            print(f"Error in {op}: {response.text}")
    except Exception as e:
        print(f"Failed to connect to {op}: {e}")

print("Testing Calculator API...")
try:
    # Test root
    r = requests.get(base_url)
    print(f"Root: {r.json()}")

    # Test operations
    test_operation("add", 10, 5)
    test_operation("subtract", 10, 5)
    test_operation("multiply", 10, 5)
    test_operation("divide", 10, 5)
    test_operation("divide", 10, 0) # Test error case
except Exception as e:
    print(f"Could not connect to server: {e}")
    print("Make sure the uvicorn server is running!")
