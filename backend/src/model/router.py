from fastapi import APIRouter, HTTPException, status
from model.utils import model_evaluate
from model.schemas import EvaluateRequest, EvaluateResponse

router = APIRouter(prefix='/api/model', tags=['model'])


@router.post('/evaluate', response_model=EvaluateResponse)
async def evaluate_text(request: EvaluateRequest):
    '''
    Takes text and returns sentiment and recommendation
    '''
    try:
        response = await model_evaluate(request)
        return response
    except HTTPException as ex:
        raise ex
    except Exception as ex:
        print(ex)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
