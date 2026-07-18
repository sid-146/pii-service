from fastapi import APIRouter

router = APIRouter()


@router.post("/mask-text")
async def mask_pii(data: dict):
    return 200


@router.post("/mask-email")
async def mask_email(data: dict):
    return 200
