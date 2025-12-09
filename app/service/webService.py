from app.db import database
from pymongo.operations import SearchIndexModel
import time

# Save embeddings to the database
def saveEmbeddings(chunks):
    database.db.chunks.insert_many(chunks)

# Create index for embeddings
def createIndexForEmbeddings():
    search_index_model = SearchIndexModel(
        name="vector_index",
        type="vectorSearch",
        definition={
            "fields": {
                "type":"vector",
                "path": "embedding",
                "numDimensions": 3072,
                "similarity": "cosine"
            }
        }
    )
    database.db.chunks.create_search_index(model=search_index_model)


def embeddingSearch(query_embeddings):
    return database.db.chunks.aggregate([
        {
           "$vectorSearch": {
                "index": "vector_index",
                "path": "embedding",
                "queryVector": query_embeddings,
                "numCandidates": 3072,
                "limit": 5
            }
        },
        {"$project": {"_id": 0, "chunk_text": 1,"parent_url":1}}
    ])