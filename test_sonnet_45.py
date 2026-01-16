#!/usr/bin/env python3
"""Test Claude Sonnet 4.5 model"""

import anthropic
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("ANTHROPIC_API_KEY")

print("="*70)
print("Testing Claude Sonnet 4.5 Model")
print("="*70)

if not api_key:
    print("ERROR: API key not found!")
    exit(1)

client = anthropic.Anthropic(api_key=api_key)

# Test models in order of preference
models_to_test = [
    ("claude-sonnet-4-5-20250929", "Sonnet 4.5 (Latest)"),
    ("claude-sonnet-4-20250514", "Sonnet 4"),
    ("claude-3-5-sonnet-20241022", "Sonnet 3.5 Oct"),
    ("claude-3-5-sonnet-20240620", "Sonnet 3.5 Jun"),
]

working_model = None

for model, desc in models_to_test:
    try:
        print(f"\nTesting: {model}")
        print(f"Description: {desc}")
        
        response = client.messages.create(
            model=model,
            max_tokens=100,
            messages=[{"role": "user", "content": "Say hello"}]
        )
        
        print(f"SUCCESS! {model} works!")
        print(f"Response: {response.content[0].text}")
        working_model = model
        break
        
    except Exception as e:
        error = str(e)
        if "not_found" in error.lower() or "404" in error:
            print(f"Not available")
        elif "401" in error or "auth" in error.lower():
            print(f"Authentication error")
        else:
            print(f"Error: {error[:60]}")

print("\n" + "="*70)
if working_model:
    print(f"\nSUCCESS: Working model found: {working_model}")
    print(f"\nCode is already updated to use: {working_model}")
    print(f"Max tokens: 8000 (respects 8K/min rate limit)")
    print(f"Web search: Enabled")
else:
    print("\nWARNING: No Sonnet models available. Falling back to Haiku.")
    print("Using: claude-3-haiku-20240307")

print("="*70)
