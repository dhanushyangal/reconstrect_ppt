#!/usr/bin/env python3
"""Test Anthropic API key"""

import os
from dotenv import load_dotenv
import anthropic

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("ANTHROPIC_API_KEY")

print("="*60)
print("Testing Anthropic API Key")
print("="*60)
print(f"\nAPI Key found: {'Yes' if api_key else 'No'}")
if api_key:
    print(f"Key length: {len(api_key)}")
    print(f"Starts with 'sk-ant': {api_key.startswith('sk-ant')}")
    print(f"First 20 chars: {api_key[:20]}...")
    print(f"Last 10 chars: ...{api_key[-10:]}")
    
    # Test the API key
    print("\n" + "="*60)
    print("Testing API connection...")
    print("="*60)
    
    try:
        client = anthropic.Anthropic(api_key=api_key)
        
        # Try with a common model
        print("\nTrying model: claude-3-5-sonnet-20241022")
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=10,
            messages=[{"role": "user", "content": "Say hi"}]
        )
        print("✅ SUCCESS! API key is valid and working!")
        print(f"Response: {response.content[0].text}")
        
    except anthropic.AuthenticationError as e:
        print("❌ AUTHENTICATION ERROR!")
        print(f"Error: {e}")
        print("\nPossible issues:")
        print("1. API key is invalid or expired")
        print("2. API key format is incorrect")
        print("3. API key doesn't have proper permissions")
        print("\nCheck your API key at: https://console.anthropic.com/")
        
    except anthropic.NotFoundError as e:
        print("WARNING: Model not found, but API key seems valid!")
        print(f"Error: {e}")
        print("\nTrying alternative models...")
        
        models_to_try = [
            "claude-3-opus-20240229",
            "claude-3-5-sonnet-20240620",
            "claude-3-sonnet-20240229",
            "claude-3-haiku-20240307"
        ]
        
        for model_name in models_to_try:
            try:
                print(f"\nTrying: {model_name}")
                response = client.messages.create(
                    model=model_name,
                    max_tokens=10,
                    messages=[{"role": "user", "content": "Say hi"}]
                )
                print(f"SUCCESS with {model_name}!")
                print(f"Response: {response.content[0].text}")
                break
            except Exception as e2:
                print(f"  Failed: {e2}")
                continue
            
    except Exception as e:
        print(f"❌ ERROR: {type(e).__name__}")
        print(f"Error: {e}")
else:
    print("\n❌ API key not found in environment!")
    print("Make sure .env file exists and contains ANTHROPIC_API_KEY")

print("\n" + "="*60)
