from pydantic import BaseModel, HttpUrl

"""Pydantic models for request and response payloads used by the API.

The module previously printed a debug statement on import, which caused
unwanted console output in production environments. The print call has been
removed to keep the module side‑effect free.
"""

class AnalyzeRequest(BaseModel):
    url: HttpUrl


class AnalyzeResponse(BaseModel):
    status: int
    response_time: str
    title: str
    meta_description: str
    h1_count: int
    missing_alt_images: int
    word_count: int
    seo_score: int
    https_enabled: bool
    robots_txt: bool
    sitemap_xml: bool