import os
import pdfplumber
import streamlit as st
from groq import Groq

# Set page configuration
st.set_page_config(page_title="Syllabus Modernizer", page_icon="📚", layout="wide")

st.title("📚 Syllabus Modernizer AI Agent")
st.write("Upload a university syllabus PDF to instantly convert theoretical concepts into modern, industry-aligned skill sets.")

# Sidebar setup for configuration
st.sidebar.header("🔑 Configuration")

# Automatically check for API key in Streamlit Secrets or prompt the user
api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    api_key = st.sidebar.text_input(
        "Enter Groq API Key:", 
        type="password", 
        help="Get a free API key at console.groq.com"
    )

uploaded_file = st.file_uploader("Upload Syllabus PDF", type=["pdf"])

# Built-in sample text for easy demo testing
sample_syllabus = """
Course: CS601 Natural Language Processing
Module 1: Rule-based parsing and regular expressions.
Module 2: TF-IDF, Vector Space Models, and Cosine Similarity for search.
Module 3: Hidden Markov Models (HMMs) and Viterbi Algorithm for sequence labeling.
Module 4: Procedural C implementation of text processing algorithms.
"""

st.markdown("---")
use_sample = st.checkbox("Or test with sample syllabus text instead")

if uploaded_file or use_sample:
    if not api_key:
        st.warning("👈 Please enter your Groq API key in the sidebar to proceed.")
    else:
        client = Groq(api_key=api_key)
        extracted_text = ""

        if use_sample:
            extracted_text = sample_syllabus
            st.info("Using built-in sample syllabus text.")
        else:
            with st.spinner("Extracting text from PDF..."):
                with pdfplumber.open(uploaded_file) as pdf:
                    for page in pdf.pages:
                        text = page.extract_text()
                        if text:
                            extracted_text += text + "\n"
            st.success("PDF contents extracted successfully!")

        with st.expander("Preview Extracted Text"):
            st.text(extracted_text[:1500] + ("..." if len(extracted_text) > 1500 else ""))

        if st.button("🚀 Generate Shadow Syllabus Bridge", type="primary"):
            with st.spinner("Analyzing curriculum with Groq..."):
                prompt = f"""
                You are an expert Computer Science Curriculum Designer and Industry Advisor.
                Analyze the following university syllabus text and generate a Markdown table called 'Shadow Syllabus Bridge'.

                For each outdated or theoretical concept found in the text:
                1. Identify the 'Legacy Syllabus Topic'.
                2. Provide the 'Modern Industry Equivalent' (e.g., Dense Embeddings, Hugging Face Transformers, Function Calling, Vector Databases).
                3. Explain 'Why the Upgrade Matters' for student employability.
                4. Suggest a practical 'Modern Hands-on Lab/Project'.

                Syllabus Text:
                {extracted_text[:4000]}
                """

                try:
                    # Model specified using reliable production identifier
                    response = client.chat.completions.create(
                        messages=[{"role": "user", "content": prompt}],
                        model="llama-3.3-70b-versatile"
                    )

                    st.markdown("### 📊 Shadow Syllabus Bridge Results")
                    st.markdown(response.choices[0].message.content)

                except Exception as e:
                    st.error(f"Error calling Groq API: {str(e)}")
