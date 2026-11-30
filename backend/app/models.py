"""Pydantic models for API requests and responses.

These models define the schema for the analyze endpoint request and response.
"""

from pydantic import BaseModel, HttpUrl


class AnalyzeRequest(BaseModel):
    """Request model containing the URL to be analyzed."""
    url: HttpUrl


class AnalyzeResponse(BaseModel):
    """Response model with detailed analysis results.

    Attributes:
        status: HTTP status code returned from the target website.
        response_time: Time taken to fetch and analyze the page (ms).
        title: Page title or placeholder if missing.
        meta_description: Meta description content or placeholder.
        h1_count: Number of <h1> tags found.
        missing_alt_images: Count of <img> tags without an alt attribute.
        word_count: Approximate word count of the page text.
        seo_score: Calculated SEO score (0‑100).
        https_enabled: Whether the page was served over HTTPS.
        robots_txt: Presence of a robots.txt file.
        sitemap_xml: Presence of a sitemap.xml file.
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