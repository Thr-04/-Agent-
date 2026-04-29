# 🚀 AI Multi-Agent Content Creation System

![demo](assets/demo.png)

## ✨ Overview
A modular multi-agent system for automated content creation:
- Topic analysis
- Draft generation
- Style optimization
- Quality evaluation (with self-refinement loop)

## 🧠 Architecture
```
User Input → Topic Agent → Draft Agent → Style Agent → Review Agent
                                     ↑_________feedback loop_______|
```

## 🔥 Features
- Multi-agent pipeline (modular design)
- Self-refinement based on evaluation score
- Style customization (e.g. Xiaohongshu, Zhihu)
- Lightweight memory system
- Clean, extensible structure

## 📦 Installation
```bash
pip install -r requirements.txt
```

## 🔑 Setup
Create `.env`:
```
OPENAI_API_KEY=your_key_here
```

## ▶️ Run
```bash
python main.py
```

## 📁 Project Structure
```
agents/
core/
memory/
main.py
```

## 💡 Example Use Case
Generate high-quality social media content automatically from a single topic input.

## 📌 Future Work
- Web UI (Streamlit)
- RAG integration
- Parallel agent execution
- Structured scoring

## 🧑‍💻 Author
Built as a multi-agent AI project for portfolio / interview demonstration.
