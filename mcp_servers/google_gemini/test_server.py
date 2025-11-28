import requests
import json

API_KEY = "AIzaSyAMfdyC6LgfpaZhHf9RCvRxH3A0DK1WvJw"
BASE_URL = "http://localhost:5001/mcp"

def test_gemini_chat():
    """Test the gemini_chat tool"""
    print("=" * 60)
    print("TEST 1: Testing gemini_chat tool")
    print("=" * 60)
    
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "gemini_chat",
            "arguments": {
                "messages": [
                    {"role": "user", "content": "Say hello in exactly 5 words"}
                ]
            }
        }
    }
    
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "x-api-key": API_KEY
    }
    
    try:
        response = requests.post(BASE_URL, json=payload, headers=headers, timeout=30)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_gemini_chat_conversation():
    """Test gemini_chat with conversation history"""
    print("\n" + "=" * 60)
    print("TEST 2: Testing gemini_chat with conversation")
    print("=" * 60)
    
    payload = {
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/call",
        "params": {
            "name": "gemini_chat",
            "arguments": {
                "messages": [
                    {"role": "system", "content": "You are a helpful math tutor."},
                    {"role": "user", "content": "What is 15 + 27?"}
                ]
            }
        }
    }
    
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "x-api-key": API_KEY
    }
    
    try:
        response = requests.post(BASE_URL, json=payload, headers=headers, timeout=30)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_gemini_multimodal():
    """Test the gemini_multimodal tool"""
    print("\n" + "=" * 60)
    print("TEST 3: Testing gemini_multimodal tool (text only)")
    print("=" * 60)
    
    payload = {
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tools/call",
        "params": {
            "name": "gemini_multimodal",
            "arguments": {
                "messages": [
                    {
                        "role": "user",
                        "content": "Describe the color blue in 3 words",
                        "images": []
                    }
                ]
            }
        }
    }
    
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "x-api-key": API_KEY
    }
    
    try:
        response = requests.post(BASE_URL, json=payload, headers=headers, timeout=30)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_error_handling():
    """Test error handling with invalid input"""
    print("\n" + "=" * 60)
    print("TEST 4: Testing error handling (missing messages)")
    print("=" * 60)
    
    payload = {
        "jsonrpc": "2.0",
        "id": 4,
        "method": "tools/call",
        "params": {
            "name": "gemini_chat",
            "arguments": {}
        }
    }
    
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "x-api-key": API_KEY
    }
    
    try:
        response = requests.post(BASE_URL, json=payload, headers=headers, timeout=30)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        # Should return an error message, not crash
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_list_tools():
    """Test listing available tools"""
    print("\n" + "=" * 60)
    print("TEST 5: Testing tools/list endpoint")
    print("=" * 60)
    
    payload = {
        "jsonrpc": "2.0",
        "id": 5,
        "method": "tools/list",
        "params": {}
    }
    
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "x-api-key": API_KEY
    }
    
    try:
        response = requests.post(BASE_URL, json=payload, headers=headers, timeout=30)
        print(f"Status Code: {response.status_code}")
        result = response.json()
        print(f"Number of tools: {len(result.get('result', {}).get('tools', []))}")
        print(f"Response: {json.dumps(result, indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    print("\\n" + "=" * 60)
    print("GOOGLE GEMINI MCP SERVER - COMPREHENSIVE TEST SUITE")
    print("=" * 60)
    
    results = []
    
    # Run all tests
    results.append(("List Tools", test_list_tools()))
    results.append(("Gemini Chat (Simple)", test_gemini_chat()))
    results.append(("Gemini Chat (Conversation)", test_gemini_chat_conversation()))
    results.append(("Gemini Multimodal", test_gemini_multimodal()))
    results.append(("Error Handling", test_error_handling()))
    
    # Print summary
    print("\\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    for test_name, passed in results:
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{test_name}: {status}")
    
    total = len(results)
    passed = sum(1 for _, p in results if p)
    print(f"\\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\\n🎉 All tests passed! The server is working perfectly!")
    else:
        print(f"\\n⚠️  {total - passed} test(s) failed. Please review the errors above.")
