import uuid
import os
import getpass
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
os.environ["GOOGLE_API_KEY"] = GEMINI_API_KEY

# Splitting text into chunks
def split_text(text):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=50,
    )
    return text_splitter.split_text(text)

# Generate Embeddings using Google Generative AI
def get_embedding(text):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001", api_key=GEMINI_API_KEY)
    vector = embeddings.embed_query(text)
    print(len(vector))
    return vector

# Create structured chunks
def create_structured_chunks(crawled_data):
    structured_chunks = []
    
    for page_data in crawled_data:
        parent_url = page_data.get("url", "")
        page_title = page_data.get("title", "Untitled")
        page_text = page_data.get("html", "")
        
        # Split the text into chunks
        chunks = split_text(page_text)
        
        # Create structured data for each chunk
        for chunk_text in chunks:
            chunk_id = str(uuid.uuid4())  # Generate unique ID
            
            structured_chunks.append({
                "chunk_id": chunk_id,
                "parent_url": parent_url,
                "page_title": page_title,
                "chunk_text": chunk_text
            })
    
    return structured_chunks

# Create embeddings for each chunk
def create_embeddings(structured_chunks):
    for chunk in structured_chunks:
        chunk["embedding"] = get_embedding(chunk["chunk_text"])
    return structured_chunks

