from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import chromadb

model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.PersistentClient(path="db")
collection = client.get_or_create_collection("docs")

def chunk_text(text, size=500, overlap=50):
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks

def ingest_pdf(path):
    reader = PdfReader(path)
    text = " ".join(page.extract_text() or "" for page in reader.pages)
    chunks = chunk_text(text)
    embeddings = model.encode(chunks).tolist()
    ids = [f"{path}-{i}" for i in range(len(chunks))]
    collection.upsert(documents=chunks, embeddings=embeddings, ids=ids)

if __name__ == "__main__":
    ingest_pdf("notes.pdf")