from fastapi import APIRouter

router=APIRouter()

@router.get('/signals')
def signal():
    return {'bias':'BUY','score':1}
