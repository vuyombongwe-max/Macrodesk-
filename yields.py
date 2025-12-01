from fastapi import APIRouter

router=APIRouter()

@router.get('/yields')
def yields():
    return {'us2y':4.16,'de2y':2.32,'spread':4.16-2.32}
