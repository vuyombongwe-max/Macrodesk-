from fastapi import APIRouter

router=APIRouter()

@router.get('/eurusd')
def price():
    return {'eurusd':1.0850}
