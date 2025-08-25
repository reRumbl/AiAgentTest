from contextlib import asynccontextmanager
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from model.router import router as model_router
from model.utils import init_models
from schemas import SuccessResponse


# --- App lifespan ---
@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_models()
    yield


# --- FastAPI App ---
app = FastAPI(
    title='Call Agent API',
    description='API агента оценки звонков',
    docs_url='/api/docs',
    redoc_url=None,
    lifespan=lifespan
)

# --- App Routers ---
app.include_router(model_router)

# --- App Middlewares ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*']
)


# --- Root Endpoint ---
@app.get('/api')
async def root():
    return SuccessResponse(message='Hello, World!')


# --- Entry point ---
if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)
