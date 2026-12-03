from pydantic import BaseModel, HttpUrl

"""Pydantic models for the Page Pulse API.

These models define the request payload for analysis and the response
structure returned to the client. No side‑effects such as printing should
occur at import time.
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

__all__ = ["AnalyzeRequest", "AnalyzeResponse"]