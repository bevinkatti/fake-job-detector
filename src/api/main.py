from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Fake Job Posting Detector API",
    description="Detect fake job postings with OCR capabilities",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Fake Job Posting Detector API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.post("/predict/text")
async def predict_from_text(request: dict):
    """Predict from text input - DEMO MODE"""
    try:
        # Demo response
        return {
            "prob_fake": 0.75,
            "label": "fake",
            "top_reasons": [
                {"feature": "free_email", "score": 0.3, "explanation": "Uses free email domain"},
                {"feature": "urgent_language", "score": 0.2, "explanation": "Contains urgent hiring language"}
            ],
            "explain_html": "<span>Demo response - real model not loaded</span>"
        }
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"error": f"Prediction failed: {str(e)}"}
        )

@app.get("/metrics")
async def get_metrics():
    """Basic metrics endpoint"""
    return {
        "model_version": "demo_v1",
        "requests_processed": 0,
        "average_response_time": 0
    }
