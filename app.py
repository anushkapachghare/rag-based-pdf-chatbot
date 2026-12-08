import streamlit as st
from rag import answer
from ingest import ingest_pdf

st.title("📚 Chat with your PDFs")

uploaded = st.file_uploader("Upload a PDF", type="pdf")
if uploaded:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded.read())
    ingest_pdf("temp.pdf")
    st.success("Document indexed!")

q = st.text_input("Ask a question")
if q:
    ans, sources = answer(q)
    st.write(ans)
    with st.expander("Sources used"):
        for s in sources:
            st.caption(s)