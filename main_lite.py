import os
import time
import uuid
from typing import Literal, Optional
from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field
from openai import AsyncOpenAI
from tenacity import retry, stop_after_attempt, wait_exponential
from config import settings

# --- BASIC LOGGING ---
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("SemanticRouter")

# --- LLM CLIENT INITIALIZATION ---
try:
    if settings.LOCAL_LLM_URL:
        logger.info(f"MODE: LOCAL LLM (Ollama) at {settings.LOCAL_LLM_URL}")
        client = AsyncOpenAI(
            api_key="ollama", 
            base_url=settings.LOCAL_LLM_URL,
            timeout=60.0
        )
    else:
        if not settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is missing for Cloud mode")
        logger.info("MODE: CLOUD OPENAI")
        client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
except Exception as e:
    logger.error(f"Failed to initialize LLM client: {e}")
    raise

# --- DATA MODELS ---
class RouteRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=10000, description="User message to route")
    request_id: Optional[str] = None

class RouteResponse(BaseModel):
    route: Literal["simple_support", "complex_task", "error"]
    response: Optional[str]
    model_used: str
    processing_time_ms: float
    retry_count: int = 0
    request_id: str
    timestamp: str

# --- APP LIFECYCLE ---
start_time = time.time()

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Semantic Router Lite Started Successfully")
    yield
    logger.info("Semantic Router Shutting Down")

app = FastAPI(
    title="Semantic Router Lite",
    description="Free Open Source Intent Router",
    version="1.0.0",
    lifespan=lifespan
)

# --- BASIC RETRY LOGIC ---
@retry(
    stop=stop_after_attempt(3), 
    wait=wait_exponential(multiplier=1, min=2, max=10),
)
async def resilient_llm_call(messages: list, model: str):
    """Basic LLM call with simple retry logic"""
    try:
        response = await client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.7 if model == settings.SMART_MODEL else 0.0,
            max_tokens=1024
        )
        return response.choices[0].message.content
    except Exception as e:
        logger.warning(f"API Call failed, retrying... Error: {e}")
        raise

# --- CORE LOGIC ---
async def get_route(message: str, request_id: str) -> str:
    """Basic route classification"""
    prompt = f"{settings.CLASSIFIER_PROMPT}\n\nInput: {message}\nLabel:"
    
    try:
        result = await resilient_llm_call(
            [{"role": "user", "content": prompt}], 
            settings.CLASSIFIER_MODEL
        )
        
        # Basic output cleaning
        result = result.lower().strip()
        if "simple" in result: 
            return "simple_support"
        if "complex" in result: 
            return "complex_task"
        
        return "simple_support"  # Fallback
        
    except Exception as e:
        logger.error(f"Route classification failed: {e}")
        return "error"

@app.post("/v1/route", response_model=RouteResponse)
async def route_message(request: RouteRequest):
    """Basic routing endpoint"""
    request_id = request.request_id or str(uuid.uuid4())
    start_time = time.time()
    
    try:
        # 1. Classify
        route = await get_route(request.message, request_id)
        
        if route == "error":
            raise HTTPException(status_code=503, detail="Route classification failed")
        
        # 2. Execute
        model_to_use = settings.FAST_MODEL if route == "simple_support" else settings.SMART_MODEL
        system_prompt = (
            "You are a helpful assistant." 
            if route == "simple_support" 
            else "You are an expert technical assistant."
        )

        response_text = await resilient_llm_call(
            [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": request.message}
            ],
            model_to_use
        )
        
        processing_time = (time.time() - start_time) * 1000
        
        logger.info(f"Success | Route: {route} | Model: {model_to_use} | Time: {processing_time:.2f}ms")
        
        response = RouteResponse(
            route=route,
            response=response_text,
            model_used=model_to_use,
            processing_time_ms=processing_time,
            retry_count=0,
            request_id=request_id,
            timestamp=datetime.utcnow().isoformat()
        )
        
        return JSONResponse(
            content=response.dict(),
            headers={"X-Router-Path": route}
        )
        
    except Exception as e:
        processing_time = (time.time() - start_time) * 1000
        logger.error(f"Failure | Error: {str(e)}")
        
        return RouteResponse(
            route="error",
            response="I apologize, but I am experiencing technical difficulties. Please try again.",
            model_used="None",
            processing_time_ms=processing_time,
            retry_count=3,
            request_id=request_id,
            timestamp=datetime.utcnow().isoformat()
        )

@app.get("/health")
async def health_check():
    """Basic health check"""
    uptime = time.time() - start_time
    return {
        "status": "healthy", 
        "mode": "local" if settings.LOCAL_LLM_URL else "cloud",
        "uptime_seconds": uptime,
        "version": "1.0.0"
    }

# Import Response for JSONResponse
from fastapi.responses import JSONResponse
