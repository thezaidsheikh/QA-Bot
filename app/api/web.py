# app/api/users.py
from fastapi import APIRouter
from pydantic import BaseModel
from app.pipeline.crawler import crawl
from app.models.webModel import CrawlerRequest
from app.pipeline.embedding import create_structured_chunks, create_embeddings
from app.db import database

web_router = APIRouter()

@web_router.post("/crawl-url")
def crawl_website(req:CrawlerRequest):
    # Fetch data from the websites - Crawl the website
    crawled_data = crawl(req.url)
    # Create structured chunks
    chunked_data = create_structured_chunks(crawled_data)
    # Create embeddings
    embedded_data = create_embeddings(chunked_data)
    # Store the data in the database
    database.db.chunks.insert_many(embedded_data)

    return "Successfully crawled and stored data"
