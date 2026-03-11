import chromadb

client = chromadb.Client()

collection = client.create_collection(name="documents")

def store_embeddings(vector,chunk_text):
    collection.add(
        ids=[str(len(collection.get()["ids"]))],
        documents=[chunk_text],
        embeddings=[vector]
    )

def query(query_vector,top_k=3):
    results = collection.query(
        query_embeddings=[query_vector],
        n_results=top_k
    )
    return results