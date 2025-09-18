import os
import pinecone
from dotenv import load_dotenv

load_dotenv()

pinecone.init(
    api_key=os.getenv("PINECONE_API_KEY"),
    environment = os.getenv("PINECONE_ENVIRONMENT")
)

index_name = os.getenv("PINECONE_INDEX_NAME")

if index_name not in pinecone.list_indexes():
    pinecone.create_index(
        index_name, dimension=768, 
        metric="cosine", 
        metadata_config={"indexed": ["text"]}
        )
    
index = pinecone.Index(index_name)

