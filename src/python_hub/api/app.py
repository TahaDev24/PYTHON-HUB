"""Optional FastAPI application exposing the initial catalog API."""

from __future__ import annotations

from dataclasses import asdict

from python_hub import __version__
from python_hub.catalog.categories import get_categories, get_category, search_categories


def create_app():
    """Create the API application.

    FastAPI is an optional dependency. Install the API extra before importing
    this module.
    """
    try:
        from fastapi import FastAPI, HTTPException
    except ImportError as exc:
        raise RuntimeError(
            "FastAPI is optional. Install PYTHON HUB with the 'api' extra."
        ) from exc

    application = FastAPI(
        title="PYTHON HUB API",
        version=__version__,
        description="Initial API for PYTHON HUB platform metadata.",
    )

    @application.get("/api/v1/health", tags=["system"])
    def health() -> dict[str, str]:
        return {"status": "ok", "version": __version__}

    @application.get("/api/v1/catalog/categories", tags=["catalog"])
    def categories(q: str = "") -> dict[str, object]:
        """List categories, or filter them with a case-insensitive search query."""
        items = search_categories(q) if q.strip() else get_categories()
        return {"items": [asdict(item) for item in items], "count": len(items)}

    @application.get("/api/v1/catalog/categories/{category_id}", tags=["catalog"])
    def category_detail(category_id: str) -> dict[str, str]:
        """Return one category by its stable identifier."""
        item = get_category(category_id)
        if item is None:
            raise HTTPException(status_code=404, detail="Catalog category not found")
        return asdict(item)

    return application


app = create_app()
