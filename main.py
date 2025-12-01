from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import fedwatch, ois, yields, eurusd, signals

app=FastAPI(title='MacroDesk Production',version='1.0')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

@app.get('/')
def home():
    return {'status':'MacroDesk production API running'}

app.include_router(fedwatch.router,prefix='/api')
app.include_router(ois.router,prefix='/api')
app.include_router(yields.router,prefix='/api')
app.include_router(eurusd.router,prefix='/api')
app.include_router(signals.router,prefix='/api')
