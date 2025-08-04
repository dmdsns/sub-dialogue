from fastapi import FastAPI
from app.api.v1.endpoints.summarize.router import router as summarize_router
from app.api.v1.endpoints.intent_discovery.router import router as discovery_router
from app.api.v1.endpoints.intent_confirm.router import router as confirm_router
from app.api.v1.endpoints.object_confirm.router import router as object_router

app = FastAPI()

app.include_router(summarize_router, prefix="/api/v1/summarize")
app.include_router(discovery_router, prefix="/api/v1/intent-discovery")
app.include_router(confirm_router, prefix="/api/v1/intent-confirm")
app.include_router(object_router, prefix="/api/v1/object-confirm")