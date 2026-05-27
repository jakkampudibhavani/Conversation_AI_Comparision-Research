# Conversation AI Comparison

This project compares different conversational AI integration approaches, including local and cloud-based architectures.

## Project Structure

- `local_direct/` - Local direct integration using Ollama
- `local_langchain/` - Local LangChain-based integration
- `cloud_direct/` - Cloud direct API integration
- `cloud_langchian/` - Cloud LangChain-based integration
- `common/` - Shared configuration, logging, STT, TTS, and utility files
- `logs/` - Runtime logs generated during experiments

## Requirements

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate