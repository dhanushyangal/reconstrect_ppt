# 🎨 How to Use PPT Daddy - Complete Guide

PPT Daddy is an AI-powered presentation generator that creates beautiful PowerPoint presentations from natural language descriptions.

## 🚀 Quick Start

### Step 1: Start the Application

**Option A: Web Interface (Recommended)**
```bash
cd pptdaddy
venv\Scripts\python.exe app.py
```

**Option B: Using Main Launcher**
```bash
cd pptdaddy
venv\Scripts\python.exe main.py
# Choose option 1 for Web Interface
```

The web interface will start at: **http://localhost:5000**

### Step 2: Open in Browser

Open your web browser and navigate to:
```
http://localhost:5000
```

## 📖 Using the Web Interface

### 1. **Describe Your Presentation**

In the chat box, describe what you want to create. Be as specific as possible!

**Good Examples:**
- ✅ "I need a pitch deck for my AI startup called DataFlow. Include: Problem, Solution, Market Size, Business Model, Traction, Team, and Ask."
- ✅ "Create a Q4 business review presentation for stakeholders. Include revenue, KPIs, product launches, and 2025 goals."
- ✅ "Make an educational presentation about climate change for high school students. Keep it visual and easy to understand."

**Tips for Better Results:**
- Specify the topic clearly
- Mention the target audience
- List key sections/slides you want
- Describe the tone (professional, casual, technical, friendly)
- Mention any specific data or information to include

### 2. **Upload Images (Optional)**

**For Branding:**
- Click "Click to upload images or drag & drop"
- Upload your logo (PNG, JPG, GIF up to 16MB)
- Upload screenshots or brand assets
- The AI will analyze colors and styling from your images

**Supported Formats:**
- PNG
- JPG/JPEG
- GIF
- WebP

**What Images Help:**
- Company logos → AI extracts brand colors
- Product screenshots → AI understands your style
- Brand guidelines → AI follows your design system

### 3. **Chat with the AI**

The AI will:
- Ask clarifying questions if needed
- Generate slides based on your description
- Allow you to refine and iterate

**Example Conversation:**
```
You: "I need a pitch deck for my startup"

AI: "Great! I'd love to help. Can you tell me:
     - What's your startup's name?
     - What problem does it solve?
     - Who is your target audience?"

You: "It's called DataFlow, we help businesses analyze data faster"

AI: "Perfect! I'll create slides covering problem, solution, market..."
```

### 4. **Download Your Presentation**

Once the AI finishes generating:
- Click the **"Download Presentation"** button
- Your PPTX file will download automatically
- Files are saved in the `exports/` folder

## 🎯 Use Cases & Examples

### Example 1: Startup Pitch Deck

**Input:**
```
"I need a pitch deck for my AI startup called DataFlow. 
Include: Problem, Solution, Market Size, Business Model, 
Traction, Team, and Ask. Use brand colors #1E40AF and #F59E0B."
```

**Result:**
- Professional pitch deck with 7-10 slides
- Brand colors applied throughout
- Ready for investor presentations

### Example 2: Business Review

**Input:**
```
"Create a Q4 business review presentation. 
Include revenue, KPIs, product launches, and 2025 goals. 
Professional tone for executives."
```

**Result:**
- Executive summary presentation
- Data-driven slides
- Professional design

### Example 3: Educational Content

**Input:**
```
"Make slides about climate change for students. 
Friendly, visual, easy to understand. 
Include: What is climate change, Causes, Effects, Solutions."
```

**Result:**
- Student-friendly presentation
- Visual and engaging
- Educational content

## 💻 Terminal Mode (Alternative)

If you prefer command-line interface:

```bash
cd pptdaddy
venv\Scripts\python.exe main.py
# Choose option 2 for Terminal Mode
```

**Terminal Features:**
- Interactive chat in terminal
- Same AI capabilities
- Image support: `image:path/to/logo.png`
- Type `quit` or `exit` to end

**Example Terminal Usage:**
```
Tell me about the presentation you want to create:
You: Create a presentation about AI trends image:assets/logo.png

AI: Analyzing your logo... I'll create slides with your brand colors...
```

## 🎨 Advanced Features

### Custom Branding

**Provide Brand Colors:**
```
"Use brand colors #1E40AF (blue) and #F59E0B (orange)"
```

**Upload Logo:**
- Drag and drop your logo
- AI extracts colors automatically
- Applies consistent branding

### Design Specifications

**Specify Style:**
- "Professional and corporate"
- "Modern and minimalist"
- "Colorful and engaging"
- "Dark theme with neon accents"

**Specify Layout:**
- "Use lots of images"
- "Focus on data visualization"
- "Keep text minimal"
- "Include charts and graphs"

### Content Refinement

**Iterate and Improve:**
```
You: "Add more details about the market size"

AI: "I'll expand the market analysis slide..."

You: "Make the design more colorful"

AI: "Updating the color scheme..."
```

## 📁 Output Files

### Generated Files Location

**HTML Slides:**
- Location: `slides/` folder
- Format: Individual HTML files per slide
- View: Open in browser (1920x1080px)

**PPTX File:**
- Location: `exports/` folder
- Format: PowerPoint (.pptx)
- Ready to use in Microsoft PowerPoint, Google Slides, etc.

**Screenshots:**
- Location: `screenshots/` folder
- Format: PNG images of each slide
- Used for PPTX conversion

## 🔧 Troubleshooting

### "ANTHROPIC_API_KEY not found"
- ✅ Already fixed! Your API key is configured in `.env`

### "Port 5000 already in use"
- Change `FLASK_PORT` in `.env` to a different port (e.g., 5001)
- Update browser URL to match

### Slides look weird in browser
- Make sure you're viewing at 100% zoom
- Use a modern browser (Chrome, Firefox, Safari, Edge)
- Slides are designed for 1920x1080px

### PPTX export fails
- Check that `exports/` directory exists
- Ensure Playwright is installed: `playwright install chromium`
- Check browser console for errors

### AI not generating slides
- Make sure your description is clear and specific
- Try rephrasing your request
- Check that Anthropic API key is valid
- Look at terminal/console for error messages

## 💡 Pro Tips

1. **Be Specific**: More details = better results
   - ❌ "Make a presentation"
   - ✅ "Create a 10-slide pitch deck for my SaaS startup"

2. **Provide Context**: Help the AI understand your needs
   - Mention your audience
   - Specify the purpose
   - Include key points to cover

3. **Use Images**: Upload logos for automatic branding
   - AI extracts colors from images
   - Ensures brand consistency

4. **Iterate**: Don't be afraid to ask for changes
   - "Make it more professional"
   - "Add more visuals"
   - "Change the color scheme"

5. **Review HTML First**: Check slides in browser before downloading PPTX
   - Easier to see full design
   - Can request changes before export

## 🎯 Workflow Example

**Complete Workflow:**

1. **Start the app:**
   ```bash
   cd pptdaddy
   venv\Scripts\python.exe app.py
   ```

2. **Open browser:** http://localhost:5000

3. **Upload logo** (optional)

4. **Describe presentation:**
   ```
   "I need a pitch deck for my AI startup. 
   Include problem, solution, market, business model, 
   team, and ask. Use professional design."
   ```

5. **Chat with AI** - Answer any questions

6. **Review slides** - AI generates HTML slides

7. **Request changes** (if needed):
   ```
   "Make the colors more vibrant"
   "Add more data to the market slide"
   ```

8. **Download PPTX** - Click download button

9. **Open in PowerPoint** - Edit further if needed

## 📚 Next Steps

- ✅ Your API key is configured
- ✅ Flask is set up
- ✅ Ready to create presentations!

**Start creating:**
```bash
cd pptdaddy
venv\Scripts\python.exe app.py
```

Then open http://localhost:5000 in your browser and start describing your presentation!

---

**Need Help?** Check the main README.md for more details.
