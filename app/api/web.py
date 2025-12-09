# app/api/users.py
from fastapi import APIRouter
from pydantic import BaseModel
from app.pipeline.crawler import crawl
from app.models.webModel import CrawlerRequest, SearchRequest
from app.pipeline.embedding import create_structured_chunks, create_embeddings, get_embedding
from app.service.webService import saveEmbeddings, createIndexForEmbeddings, embeddingSearch
from app.pipeline.generate import generate_response
from app.utils.crawlingFilter import create_string_from_chunks

web_router = APIRouter()

@web_router.post("/crawl")
def crawl_website(req:CrawlerRequest):
    # Fetch data from the websites - Crawl the website
    crawled_data = crawl(req.crawl_urls)
    if(len(crawled_data) == 0):
        return "No data crawled"
    # Create structured chunks
    chunked_data = create_structured_chunks(crawled_data)
    # Create embeddings
    embedded_data = create_embeddings(chunked_data)
    # Store the data in the database
    saveEmbeddings(embedded_data)
    # Creating index for the embeddings
    # createIndexForEmbeddings()
    return "Successfully crawled and stored data"


@web_router.post("/ask")
def ai_search(req:SearchRequest):
    try:
        query_embedding = get_embedding(req.question)
    
        # Convert cursor to list to avoid exhaustion
        results = list(embeddingSearch(query_embedding))
        
        url = create_string_from_chunks(results,"parent_url")
        context = create_string_from_chunks(results,"chunk_text")

        response = generate_response(context, req.question,url)
        return response
    except Exception as e:
        return str(e)
    
