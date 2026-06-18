from fastapi import APIRouter, HTTPException, status
from backend.models.schemas import ConvertRequest, ConvertResponse
from backend.services.tone_converter import ToneConverter

router = APIRouter()
converter = ToneConverter()

@router.post("/convert", response_model=ConvertResponse)
async def convert_tone(payload: ConvertRequest):
    try:
        converted_text = await converter.convert(
            text=payload.text,
            target_audience=payload.target_audience
        )
        return ConvertResponse(
            converted_text=converted_text,
            target_audience=payload.target_audience,
            original_text=payload.text
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"말투 변환 처리 중 오류가 발생했습니다: {str(e)}"
        )
