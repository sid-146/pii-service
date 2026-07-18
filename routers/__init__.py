from fastapi import APIRouter

from routers import masker

router = APIRouter()

router.include_router(
    masker.router,
    prefix="/mask",
    tags=["Masking"],
)


__all__ = ["router"]
