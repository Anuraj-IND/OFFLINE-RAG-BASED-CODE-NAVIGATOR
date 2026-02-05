# 🤖 AI Codebase Navigator

**Perfect for tech students and learners!** Document your private code projects, understand complex codebases, or explore GitHub repositories with AI-powered Q&A. All running locally on your machine - no API keys, no cloud uploads, your code stays private.

## 🎯 Who is this for?

- **Tech Students**: Document and understand your coding projects
- **Learners**: Explore and learn from open-source codebases
- **Developers**: Quickly navigate unfamiliar codebases
- **Anyone with 4GB+ VRAM**: Optimized for low-end systems!

## ✨ Key Features

- 🚀 **Zero Configuration**: No `.env` files, no API keys, no complex setup
- 📦 **Works with ZIP files or GitHub repos**: Upload your code or clone directly
- 🔄 **Easy Model Switching**: Just change the model name and pull it - that's it!
- 💻 **Low-End System Friendly**: Default 3B/4B models run smoothly on 4GB VRAM
- 🔒 **100% Private & Offline**: Runs completely offline - your code never leaves your machine, no internet required after setup
- 💬 **Stateful Chat History**: Maintains conversation context across questions - the AI remembers your previous questions and answers
- 🗑️ **Easy Reset**: One-click reset button to clear everything and start fresh when done
- 📚 **Supports All File Types**: Code files, PDFs, documents, config files, and more

## 📋 Prerequisites

1. **Python 3.8+**: [Download Python](https://www.python.org/downloads/)
2. **Ollama**: [Download Ollama](https://ollama.com/)
3. **Git** (for GitHub cloning): [Download Git](https://git-scm.com/)

## 🚀 Quick Start (3 Steps!)

### Step 1: Install Dependencies

```bash
cd projectLLM/backend
pip install -r requirements.txt
```

**That's it!** No virtual environment needed, no `.env` files, no configuration. Just install and go.

### Step 2: Pull AI Models

Pull the default models optimized for low-end systems (4GB VRAM):

```bash
# Embedding model (required)
ollama pull nomic-embed-text

# Chat model - choose one (both work on 4GB VRAM)
ollama pull qwen2.5:3b-instruct
# OR
ollama pull qwen3:4b
```

### Step 3: Run the Application

**Terminal 1 - Start Backend:**
```bash
cd projectLLM/backend
uvicorn app:app --reload
```

**Terminal 2 - Open Frontend:**
Simply open `projectLLM/frontend/index.html` in your browser (or use VS Code Live Server).

That's it! You're ready to explore codebases! 🎉

## 💡 How to Use

1. **Upload Your Code**:
   - Upload a ZIP file of your project, OR
   - Enter a GitHub URL to clone directly
   
2. **Index the Repository**:
   - Click "Index Now" to process your code
   - Wait for indexing to complete (usually takes 30-60 seconds)
   
3. **Ask Questions**:
   - Ask anything about your codebase!
   - Examples: "How does authentication work?", "Explain the main function", "What does this file do?"
   - **Chat History**: The AI remembers your conversation! Ask follow-up questions like "Can you explain that in more detail?" and it will understand the context
   
4. **When Done - Reset**:
   - Click the "Reset Repository & Index" button to clear everything
   - This removes all uploaded code, indexes, and chat history
   - Perfect for starting fresh with a new project!

## 🔄 Switching Models (Super Easy!)

Want to use a different model? It's incredibly simple:

1. **Pull the new model:**
   ```bash
   ollama pull llama3.2:3b
   # or any other model you prefer
   ```

2. **Update model name in code:**
   Open `projectLLM/backend/rag/query.py` and change:
   ```python
   # Line 35-36 (or 73-74)
   llm = OllamaLLM(
       model="qwen3:4b",  # ← Change this to your model name
       ...
   )
   ```

3. **Restart the backend** - Done! 🎉

**That's literally it!** No config files, no environment variables, just change the model name.

### Recommended Models for Low-End Systems (4GB VRAM)

- `qwen2.5:3b-instruct` - Fast and efficient
- `qwen3:4b` - Good balance of speed and quality
- `llama3.2:3b` - Great alternative
- `phi3:mini` - Microsoft's efficient model

For systems with more VRAM (8GB+), you can use larger models like `qwen2.5:7b`, `llama3.1:8b`, etc.

## 📂 Project Structure

```
projectLLM/
├── backend/
│   ├── app.py              # FastAPI server
│   ├── requirements.txt    # Python dependencies (just install this!)
│   └── rag/
│       ├── indexer.py      # Code indexing logic
│       └── query.py        # RAG querying & LLM interaction (change model here!)
└── frontend/
    └── index.html          # Single-file UI (no build needed!)
```

## 🔒 Privacy & Offline Capabilities

**Your code stays 100% private:**
- ✅ **Runs completely offline** - No internet connection needed after initial setup (except for GitHub cloning)
- ✅ **No cloud uploads** - Everything processes locally on your machine
- ✅ **No API keys** - No external services, no data collection
- ✅ **No telemetry** - We don't track anything, your code never leaves your computer
- ✅ **Stateful conversations** - Chat history is stored locally in your browser, not sent anywhere

Perfect for private projects, proprietary code, or sensitive repositories!

## 🎨 What You'll See

- **Dark-themed UI** (GitHub-style) with intuitive workflow
- **Upload/Clone section** at the top
- **Index section** (unlocks after upload)
- **Chat interface** (unlocks after indexing) with conversation history
- **Reset button** at the bottom to clear everything when done

## ⚠️ Troubleshooting

- **"Backend not reachable"**: Make sure `uvicorn` is running on port 8000
- **"Ollama connection failed"**: Ensure Ollama is running (it usually auto-starts)
- **"Model not found"**: Run `ollama pull <model-name>` for the model you're using
- **Out of memory**: Use a smaller model (3B instead of 7B+) or reduce `num_ctx` in `query.py`

## 🎓 Perfect For

- **Documenting your projects**: Upload your code and ask questions to create documentation
- **Learning from codebases**: Clone open-source repos and understand how they work
- **Code reviews**: Get explanations of complex code sections
- **Onboarding**: Quickly understand new codebases you're joining

## 🔧 Technical Details

- **RAG System**: Uses FAISS vector store for semantic search
- **Embeddings**: nomic-embed-text (lightweight, fast)
- **Default Models**: 3B/4B parameter models optimized for 4GB VRAM
- **Supported Files**: All code extensions, PDFs, documents, config files, and more

---

**Made for learners, by learners.** Keep coding! 🚀
