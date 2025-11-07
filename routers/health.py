"""Health‑check endpoint.

FastAPI users often expose a simple endpoint that can be used by load
balancers or monitoring tools to verify that the application is
responding.
"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    """Return a simple status message.

    Returns
    -------
    JSON - ``{"status": "ok"}``
    """
    return {"status": "ok"}
