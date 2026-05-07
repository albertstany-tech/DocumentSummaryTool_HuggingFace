# 📄 Document Summarization Tool

## Problem Statement
With the increasing amount of information in documents, it becomes crucial to quickly understand the core content. This app enables users to upload PDFs and get concise summaries using powerful transformer models — all with a simple UI.

## Architecture
- **Frontend**: Streamlit for interactive user interface
- **Backend**: Hugging Face Transformers for summarization logic
- **PDF Engine**: pdfplumber for extracting text from PDF files

## How it Works
User → Streamlit → pdfplumber → Hugging Face Transformers → Summary → Back to User

## Run Instructions

1. Clone this repository:
   ```bash
   git clone https://github.com/AlbertStany/HuggingFace_DocSumTool.git
   cd pdf-summarizer
2. Create a virtual environment (optional but recommended):
    ```bash
    python -m venv venv
    source venv/bin/activate  # macOS/Linux
    venv\Scripts\activate     # Windows
3. Install dependencies:
     ```bash
     pip install -r requirements.txt
4. Run the app:
     ```bash
     streamlit run app.py

## Tech Stack
- Hugging Face Transformers (facebook/bart-large-cnn)
- FastAPI
- pdfplumber
- Streamlit
- Python