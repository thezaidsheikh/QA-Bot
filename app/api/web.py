# app/api/users.py
from fastapi import APIRouter
from pydantic import BaseModel

from app.crawl.crawler import crawl
from app.models.webModel import CrawlerRequest

web_router = APIRouter()

@web_router.post("/crawl-url")
def crawl_website(req:CrawlerRequest):
    return crawl(req.url)
