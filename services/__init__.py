from services.masking import MaskingService

def get_masking_service():
  return MaskingService()

__all__ = ['get_masking_service']
