from pinecone import Pinecone
import os
from dotenv import load_dotenv

load_dotenv()

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

INDEX_NAME = "pdf-chat"

# Create index if it doesn't exist
if INDEX_NAME not in pc.list_indexes().names():
    pc.create_index(
        name=INDEX_NAME,
        dimension=384,
        metric="cosine", # Cosine similarity
        spec={"serverless": {"cloud": "aws", "region": "us-east-1"}}
    )

index = pc.Index(INDEX_NAME)

def store_embeddings(chunks, embeddings):

    vectors = []

    for i, chunk in enumerate(chunks):
        vectors.append({
            "id": str(i),
            "values": embeddings[i].tolist(),
            "metadata": {"text": chunk}
        })

    index.upsert(vectors)