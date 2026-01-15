import streamlit as st
import nltk
from PyPDF2 import PdfReader

nltk.download("punkt", quiet=True)

st.set_page_config(page_title="Text Chunking Web App", layout="wide")

st.title("NLP Semantic Text Chunking")
st.write("This app extracts text from a PDF and performs semantic sentence chunking.")

uploaded_file = st.file_uploader("Upload the Lab PDF file", type=["pdf"])

if uploaded_file is not None:
    try:
        reader = PdfReader(uploaded_file)
        pages_text = []
        for page in reader.pages:
            page_text = page.extract_text() or ""
            pages_text.append(page_text)

        full_text = " ".join(pages_text).strip()

        if not full_text:
            st.warning("No text could be extracted from this PDF.")
        else:
            sentences = nltk.sent_tokenize(full_text)
            
            st.success(f"Successfully processed {len(sentences)} sentences.")

            st.subheader("Extracted Text Sample (Indices 58 to 68)")
            
            if len(sentences) > 68:
                for i in range(58, 69):
                    st.markdown(f"**Sentence {i}:** {sentences[i]}")
            else:
                st.info(f"The document only has {len(sentences)} sentences. Indices 58-68 are not available.")

            with st.expander("Show first 1000 characters of raw text"):
                st.text(full_text[:1000])

    except Exception as e:
        st.error(f"Error reading PDF: {e}")
else:
    st.info("Please upload the lab question PDF to proceed.")