# Model Compatibility Guide

## Current Setup: Claude 3 Haiku

**Model:** `claude-3-haiku-20240307`
- ✅ Works with your API key
- ✅ Supports basic tool use (generate_ppt)
- ❌ Does NOT support `web_search_20250305` tool
- ⚠️ Max output tokens: 4096 (limited compared to larger models)

## What's Working

✅ **PPT Generation** - Fully functional
- Can create presentations
- Can generate HTML slides
- Can export to PPTX
- All core features work

❌ **Web Search** - Disabled
- Web search tool is not available with Haiku
- The code has been updated to exclude web_search
- AI will use its training data instead

## If You Want Full Features (Including Web Search)

To use **all features** including web search, you need a model that supports it:

### Option 1: Upgrade Your API Key (Recommended)

Get access to models that support web_search:
- `claude-3-5-sonnet-20241022` (or newer)
- `claude-3-opus-20240229`
- `claude-sonnet-4-5-20250929`

**How to check:**
1. Go to https://console.anthropic.com/
2. Check your API key permissions
3. See which models are available
4. Update the model name in the code if you get access

### Option 2: Use Current Setup (Works Fine)

The current Haiku setup works great for:
- Creating presentations from user input
- Generating slides
- Exporting to PPTX
- All core functionality

You just won't have automatic web search - the AI will ask users for information instead.

## Code Changes Made

1. **Removed web_search from tools** when using Haiku
2. **Updated system prompt** to not require web_search
3. **Made web_search optional** - can be enabled if you upgrade models

## How to Switch Models (If You Get Access)

If you get access to Sonnet or Opus models:

1. **Update model name** in `agent/main_chat.py`:
   ```python
   model_name = "claude-3-5-sonnet-20241022"  # or your available model
   ```

2. **Enable web_search** in `agent/main_chat.py`:
   ```python
   tools_to_use = MAIN_CHAT_TOOLS_WITH_WEB_SEARCH  # Enable web search
   ```

3. **Update max_tokens** if needed:
   ```python
   max_tokens=8192  # Sonnet supports more tokens
   ```

4. **Update model in `agent/ppt_agent.py`** as well

## Current Limitations

- **No web search** - AI uses training data only
- **4096 token limit** - Responses may be shorter
- **Haiku model** - Less powerful than Sonnet/Opus but faster and cheaper

## What Works Great

✅ Full PPT generation workflow
✅ Image analysis for branding
✅ HTML slide creation
✅ PPTX export
✅ All core presentation features
✅ Fast and cost-effective

## Summary

**Your current setup works perfectly for creating presentations!** 

The only missing feature is automatic web search, but the AI can still create excellent presentations by asking users for information and using its training data.

If you need web search, you'll need to upgrade your API key to access Sonnet or Opus models.
