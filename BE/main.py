from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import pdfplumber
from transformers import pipeline
import os

app = FastAPI()

# Initialize summarizer
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def count_words(text: str) -> int:
    """Helper function to count words"""
    return len(text.split())

@app.post("/summarize")
async def summarize_pdf(file: UploadFile = File(...), max_words: int = 100):
    try:
        # 1. Extract text from ALL pages
        with pdfplumber.open(file.file) as pdf:
            text = "\n".join([
                page.extract_text() or "" 
                for page in pdf.pages
            ]).strip()
        
        # 2. Validate text length
        word_count = count_words(text)
        if word_count < 15:
            raise HTTPException(400, "Text too short (need 15+ words)")
        
        # 3. Convert word count to token lengths (approximate)
        # BART uses ~1.3 tokens per word on average
        max_length = int(max_words * 1.3)
        min_length = int(max_words * 0.5)  # Half of target length
        
        # 4. Summarize with token length control
        summary = summarizer(
            text,
            max_length=max_length,
            min_length=min_length,
            truncation=True,
            do_sample=False
        )[0]['summary_text']
        
        return JSONResponse({
            "summary": summary,
            "original_words": word_count,
            "summary_words": count_words(summary),
            "page_count": len(pdf.pages),
            "compression_ratio": word_count / count_words(summary)
        })

    except Exception as e:
        raise HTTPException(500, f"Error: {str(e)}")