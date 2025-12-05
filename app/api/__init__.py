# app/api/__init__.py
from fastapi import APIRouter
from .web import web_router

router = APIRouter()
router.include_router(web_router, prefix="/web", tags=["web"])

__all__ = ["router"]
