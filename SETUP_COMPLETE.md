# PPT Daddy Setup Complete! ✅

The PPT Daddy presentation generator has been successfully cloned and set up.

## What's Been Done

1. ✅ Repository cloned from GitHub
2. ✅ Virtual environment created (`venv/`)
3. ✅ All dependencies installed:
   - flask
   - anthropic
   - python-dotenv
   - playwright
   - python-pptx
   - Pillow
4. ✅ Playwright Chromium browser installed
5. ✅ Required directories created:
   - `slides/` - Generated HTML slides
   - `exports/` - Generated PPTX files
   - `screenshots/` - Slide screenshots
   - `uploads/` - Uploaded user images
   - `assets/` - Brand assets (logos, images)
6. ✅ `.env` file created from template

## Next Steps

### 1. Add Your API Key

Edit the `.env` file in the `pptdaddy` directory and replace `your-api-key-here` with your actual Anthropic API key:

```
ANTHROPIC_API_KEY=your-actual-api-key-here
FLASK_PORT=5000
FLASK_DEBUG=True
FLASK_SECRET_KEY=change-this-to-a-random-secret-key-in-production
```

Get your API key from: https://console.anthropic.com/

### 2. Run the Application

**Option A: Web Interface (Recommended)**
```bash
cd pptdaddy
venv\Scripts\python.exe main.py
# Choose option 1 for Web Interface
# Then open http://localhost:5000 in your browser
```

**Option B: Direct Web Launch**
```bash
cd pptdaddy
venv\Scripts\python.exe app.py
# Open http://localhost:5000 in your browser
```

**Option C: Terminal Interactive Mode**
```bash
cd pptdaddy
venv\Scripts\python.exe main.py
# Choose option 2 for Terminal Mode
```

### 3. Quick Test Mode

Generate a presentation with a single command:
```bash
cd pptdaddy
venv\Scripts\python.exe main.py "Create a Q4 roadmap presentation"
```

## Project Structure

```
pptdaddy/
├── main.py              # Entry point (CLI launcher)
├── app.py              # Flask web application
├── .env                # Environment variables (add your API key here!)
├── templates/
│   └── index.html      # Web UI
├── agent/              # AI agents
├── utils/              # Utilities (screenshot, export)
├── slides/             # Generated HTML slides
├── exports/            # Generated PPTX files
├── screenshots/        # Slide screenshots
├── uploads/            # Uploaded user images
└── assets/             # Brand assets
    ├── logos/
    └── images/
```

## Features

- 🌐 Web Interface with drag-and-drop file upload
- 🤖 AI-Powered Generation using Anthropic Claude
- 🎨 Custom Branding (colors, logos, guidelines)
- 📸 Image Analysis for brand consistency
- 🔍 Web Search for current information
- 💼 Professional Templates with Tailwind CSS
- 📊 PPTX Export to PowerPoint format
- 🖼️ HTML Slides viewable in browser (1920x1080px)

## Troubleshooting

**"ANTHROPIC_API_KEY not found"**
- Make sure you edited the `.env` file and added your API key

**"Playwright browser not found"**
- Already installed, but if issues occur, run:
  ```bash
  venv\Scripts\python.exe -m playwright install chromium
  ```

**Port 5000 already in use**
- Change `FLASK_PORT` in `.env` to a different port (e.g., 5001)

## Need Help?

Check the main README.md for more detailed documentation and examples.

Enjoy creating presentations! 🎨
