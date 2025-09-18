import os
import google.generativeai as genai
from pinecone_utils import index
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GENAI_API_KEY"))

def get_embedding(text: str) -> list:
    model = genai.get_model("embedding-001")
    response = model.embed_content(
        content = text,
        task_type = "retrieval_document"
    )

    return response["embedding"]

def ingest_doc(doc_id,content, tag = "general"):
    vector = get_embedding(content)
    index.upsert(
        [
            {
                "id": doc_id,
                "values": vector,
                "metadata": {"text":content, "tag":tag}
            }
        ]
    )


def similarity_search(query: str, tag: str=None, top_k=3):
    vector = get_embedding(query)
    filter = {"tag":{"$eq":tag}} if tag else None

    res = index.query(
        vector = vector,
        top_k = top_k,
        include_metadata = True,
        filter = filter
    )

    return [match["metadata"]["text"] for match in res["matches"]]

def generate_answer(query: str, tag: str = None):
    context_chunks = similarity_search(query, tag)
    context = "\n".join(context_chunks)

    prompt = f""" Answer the question based on the context below:

Context:
{context}

Question: {query}
"""
    model = genai.GenerativeModel("gemini-pro")
    response = model.generate_content(prompt)
    return response.text
