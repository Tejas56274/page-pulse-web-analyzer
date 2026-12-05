"""Pydantic models for the Page Pulse API.

Defines request and response schemas used by the FastAPI endpoints.
"""

from pydantic import BaseModel, HttpUrl


class AnalyzeRequest(BaseModel):
    """Request payload containing the URL to be analyzed."""

    url: HttpUrl


class AnalyzeResponse(BaseModel):
    """Response payload returned after analyzing a website.

    Fields correspond to the data produced by ``app.parser.analyze_page``.
    """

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