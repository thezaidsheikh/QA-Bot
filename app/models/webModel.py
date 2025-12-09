from pydantic import BaseModel

class CrawlerRequest(BaseModel):
    crawl_urls:list[str]

class SearchRequest(BaseModel):
    question:str
