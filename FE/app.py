import streamlit as st
import requests
from io import BytesIO
import os

# Disable file watcher
os.environ["STREAMLIT_SERVER_ENABLE_FILE_WATCHER"] = "false"

# App Configuration
st.set_page_config(
    page_title="PDF Summarizer (Word Count Control)",
    page_icon="📄",
    layout="centered"
)

# Title and Description
st.title("📄 PDF Summarizer")
st.markdown("""
Upload a PDF to generate a concise summary with **precise word count control**.
""")

# File Upload Section
uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"],
    help="Supports multi-page documents"
)

# Word Count Control
col1, col2 = st.columns(2)
with col1:
    max_words = st.slider(
        "Target summary length (words)",
        min_value=30,
        max_value=300,
        value=100,
        step=10,
        help="Approximate number of words in the summary"
    )
with col2:
    st.markdown("""
    <br>
    <small>💡 Typical lengths:</small>
    <ul style="margin-top:0.2rem;">
    <li><small>30-50 words: Bullet points</small></li>
    <li><small>100 words: Brief summary</small></li>
    <li><small>200+ words: Detailed summary</small></li>
    </ul>
    """, unsafe_allow_html=True)

# Generate Button
if uploaded_file and st.button("✨ Generate Summary", type="primary"):
    with st.spinner("Analyzing document..."):
        try:
            # Call FastAPI backend
            response = requests.post(
                "http://localhost:8001/summarize",
                files={"file": uploaded_file},
                params={"max_words": max_words},
                timeout=120  # 2 minutes timeout
            )

            if response.status_code == 200:
                result = response.json()
                
                # Display Results
                st.success("Summary generated successfully!")
                
                # Metrics Row
                cols = st.columns(3)
                cols[0].metric("Pages Processed", result["page_count"])
                cols[1].metric("Original Words", result["original_words"])
                cols[2].metric("Summary Words", result["summary_words"])
                
                # Summary Box
                st.subheader("Summary")
                st.write(result["summary"])
                
                # Compression Info
                st.caption(f"📉 Compression ratio: {result['compression_ratio']:.1f}x reduction")
            
            else:
                error_detail = response.json().get("detail", "Unknown error")
                if "too short" in error_detail.lower():
                    st.error("""
                    ❌ Document too short for summarization
                    - Minimum 15 words required
                    - Try a longer document
                    """)
                else:
                    st.error(f"Backend Error: {error_detail}")

        except requests.exceptions.RequestException as e:
            st.error(f"🔌 Connection Error: {str(e)}")
        except Exception as e:
            st.error(f"⚠️ Unexpected Error: {str(e)}")

# Footer
st.markdown("---")
st.caption("""
Powered by Hugging Face BART | 
[FastAPI Backend](http://localhost:8000/docs) | 
Word count precision enabled
""")