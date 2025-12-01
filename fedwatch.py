from fastapi import APIRouter

router=APIRouter()

@router.get('/fedwatch')
def get_fedwatch():
    return {'probabilities':{'hold':82,'cut25':10,'cut50':3}}
