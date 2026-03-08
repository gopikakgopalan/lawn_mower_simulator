import requests
import json
import os

# The API endpoint (works for both local and Docker-mapped ports)
URL = "http://localhost:8000/simulator"
TEST_DIR = "test_inputs"

def run_tests():
    # Get all JSON files from your test directory
    files = [f for f in os.listdir(TEST_DIR) if f.endswith('.json')] #iterates through all json files inside test_inputs
    
    for filename in files:
        filepath = os.path.join(TEST_DIR, filename)
        with open(filepath, 'r') as f:
            payload = json.load(f)
            
        print(f"--- Running Scenario: {filename} ---")
        try:
            response = requests.post(URL, json=payload)
            print(f"Status: {response.status_code}")
            print(f"Result: {json.dumps(response.json(), indent=2)}\n")
        except Exception as e:
            print(f"Connection Error: {e}")

if __name__ == "__main__":
    run_tests()