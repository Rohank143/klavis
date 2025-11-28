import requests
import json
import sys

API_KEY = "AIzaSyAMfdyC6LgfpaZhHf9RCvRxH3A0DK1WvJw"
BASE_URL = "http://localhost:5001/mcp"

print("Testing connection to server...")
print(f"URL: {BASE_URL}")
print(f"API Key: {API_KEY[:20]}...")

try:
    # Simple test
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/list",
        "params": {}
    }
    
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "x-api-key": API_KEY
    }
    
    print("\\nSending request...")
    response = requests.post(BASE_URL, json=payload, headers=headers, timeout=10)
    
    print(f"\\nStatus Code: {response.status_code}")
    print(f"Headers: {dict(response.headers)}")
    print(f"\\nResponse Text:\\n{response.text}")
    
    if response.status_code == 200:
        print("\\n✅ Server is responding!")
        data = response.json()
        print(f"\\nParsed JSON:\\n{json.dumps(data, indent=2)}")
    else:
        print(f"\\n❌ Server returned error status: {response.status_code}")
        
except requests.exceptions.ConnectionError as e:
    print(f"\\n❌ Connection Error: {e}")
    print("Make sure the server is running on port 5001")
except requests.exceptions.Timeout as e:
    print(f"\\n❌ Timeout Error: {e}")
except Exception as e:
    print(f"\\n❌ Error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
