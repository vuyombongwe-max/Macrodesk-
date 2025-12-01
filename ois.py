from fastapi import APIRouter

router=APIRouter()

@router.get('/ois')
def get_ois():
    return {'curve':{'1m':3.72,'3m':3.65,'1y':3.34}}
