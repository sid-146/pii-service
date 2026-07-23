from typing import Annotated
from fastapi import APIRouter, Depends

from services import get_masking_service, MaskingService

router = APIRouter()

@router.post("/mask-text")
async def mask_pii(data: dict, masker:MaskingService =  Depends(get_masking_service)):
    return 200


@router.post("/mask-email")
async def mask_email(data: dict, masker:MaskingService=Depends(get_masking_service)):
    return 200
