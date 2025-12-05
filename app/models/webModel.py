from pydantic import BaseModel

class CrawlerRequest(BaseModel):
    url:list[str]