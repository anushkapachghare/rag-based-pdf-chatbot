
import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors
from sentence_transformers import SentenceTransformer
import chromadb

load_dotenv()

model = SentenceTransformer("all-MiniLM-L6-v2")

collection = chromadb.PersistentClient(
    path="db"
).get_or_create_collection("docs")

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def answer(question, k=4):

    q_emb = model.encode([question]).tolist()

    res = collection.query(
        query_embeddings=q_emb,
        n_results=k
    )

    context = "\n\n".join(res["documents"][0])

    prompt = f"""
    Answer ONLY using the context below.
    If the answer is not in the context,
    say "I don't know."

    Context:
    {context}

    Question: {question}
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
            )

            return response.text, res["documents"][0]

        except errors.ServerError as e:
            if attempt == 2:
                return (
                    "Gemini server is temporarily unavailable. "
                    "Please try again later.",
                    res["documents"][0]
                )

            time.sleep(2 ** (attempt + 1))

