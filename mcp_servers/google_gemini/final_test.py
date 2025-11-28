import requests
import json

API_KEY = "AIzaSyAMfdyC6LgfpaZhHf9RCvRxH3A0DK1WvJw"
BASE_URL = "http://localhost:5001/mcp"

def parse_sse_response(text):
    """Parse SSE format response"""
    lines = text.strip().split('\n')
    for line in lines:
        if line.startswith('data: '):
            try:
                return json.loads(line[6:])  # Skip 'data: ' prefix
            except:
                pass
    return None

print("=" * 70)
print("GOOGLE GEMINI MCP SERVER - COMPREHENSIVE TEST REPORT")
print("=" * 70)

headers = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "x-api-key": API_KEY
}

# TEST 1: List Tools
print("\n[TEST 1] Listing Available Tools")
print("-" * 70)
payload = {"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}
try:
    response = requests.post(BASE_URL, json=payload, headers=headers, timeout=10)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = parse_sse_response(response.text)
        if data:
            tools = data.get('result', {}).get('tools', [])
            print(f"✅ SUCCESS - Found {len(tools)} tools:")
            for tool in tools:
                print(f"   - {tool.get('name')}: {tool.get('description', '')[:60]}...")
        else:
            print(f"Response: {response.text[:200]}")
    else:
        print(f"❌ FAILED - Status {response.status_code}")
except Exception as e:
    print(f"❌ ERROR: {e}")

# TEST 2: Gemini Chat - Simple
print("\n[TEST 2] Testing gemini_chat (Simple Query)")
print("-" * 70)
payload = {
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/call",
    "params": {
        "name": "gemini_chat",
        "arguments": {
            "messages": [{"role": "user", "content": "Say 'Hello World' in exactly 2 words"}]
        }
    }
}
try:
    response = requests.post(BASE_URL, json=payload, headers=headers, timeout=30)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = parse_sse_response(response.text)
        if data:
            result = data.get('result', {})
            content = result.get('content', [])
            if content and len(content) > 0:
                text = content[0].get('text', '')
                print(f"✅ SUCCESS - Gemini Response: {text}")
            else:
                print(f"Response structure: {json.dumps(result, indent=2)[:300]}")
        else:
            print(f"Raw response: {response.text[:300]}")
    else:
        print(f"❌ FAILED - Status {response.status_code}")
except Exception as e:
    print(f"❌ ERROR: {e}")

# TEST 3: Gemini Chat - With System Message
print("\n[TEST 3] Testing gemini_chat (With System Message)")
print("-" * 70)
payload = {
    "jsonrpc": "2.0",
    "id": 3,
    "method": "tools/call",
    "params": {
        "name": "gemini_chat",
        "arguments": {
            "messages": [
                {"role": "system", "content": "You are a helpful math tutor."},
                {"role": "user", "content": "What is 25 + 17?"}
            ]
        }
    }
}
try:
    response = requests.post(BASE_URL, json=payload, headers=headers, timeout=30)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = parse_sse_response(response.text)
        if data:
            result = data.get('result', {})
            content = result.get('content', [])
            if content and len(content) > 0:
                text = content[0].get('text', '')
                print(f"✅ SUCCESS - Gemini Response: {text}")
            else:
                print(f"Response structure: {json.dumps(result, indent=2)[:300]}")
    else:
        print(f"❌ FAILED - Status {response.status_code}")
except Exception as e:
    print(f"❌ ERROR: {e}")

# TEST 4: Gemini Multimodal
print("\n[TEST 4] Testing gemini_multimodal (Text Only)")
print("-" * 70)
payload = {
    "jsonrpc": "2.0",
    "id": 4,
    "method": "tools/call",
    "params": {
        "name": "gemini_multimodal",
        "arguments": {
            "messages": [
                {"role": "user", "content": "Describe the color red in 3 words", "images": []}
            ]
        }
    }
}
try:
    response = requests.post(BASE_URL, json=payload, headers=headers, timeout=30)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = parse_sse_response(response.text)
        if data:
            result = data.get('result', {})
            content = result.get('content', [])
            if content and len(content) > 0:
                text = content[0].get('text', '')
                print(f"✅ SUCCESS - Gemini Response: {text}")
            else:
                print(f"Response structure: {json.dumps(result, indent=2)[:300]}")
    else:
        print(f"❌ FAILED - Status {response.status_code}")
except Exception as e:
    print(f"❌ ERROR: {e}")

# TEST 5: Error Handling
print("\n[TEST 5] Testing Error Handling (Missing Messages)")
print("-" * 70)
payload = {
    "jsonrpc": "2.0",
    "id": 5,
    "method": "tools/call",
    "params": {
        "name": "gemini_chat",
        "arguments": {}
    }
}
try:
    response = requests.post(BASE_URL, json=payload, headers=headers, timeout=10)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = parse_sse_response(response.text)
        if data:
            result = data.get('result', {})
            content = result.get('content', [])
            if content and len(content) > 0:
                text = content[0].get('text', '')
                if 'Error' in text or 'error' in text:
                    print(f"✅ SUCCESS - Proper error handling: {text}")
                else:
                    print(f"Response: {text}")
    else:
        print(f"Status {response.status_code}")
except Exception as e:
    print(f"❌ ERROR: {e}")

print("\n" + "=" * 70)
print("TEST SUITE COMPLETED")
print("=" * 70)
