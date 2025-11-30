from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from enum import Enum

class JobLabel(str, Enum):
    FAKE = ""fake""
    LEGIT = ""legit""

class BoundingBox(BaseModel):
    field: str
    box: List[int]  # [x, y, width, height]
    confidence: float
    text: str

class ExtractedFields(BaseModel):
    title: Optional[str] = None
    company: Optional[str] = None
    description: Optional[str] = None
    email: Optional[str] = None
    salary: Optional[str] = None
    location: Optional[str] = None
    contact: Optional[str] = None
    posting_date: Optional[str] = None

class OCRResponse(BaseModel):
    extracted_fields: ExtractedFields
    bounding_boxes: List[BoundingBox]
    aggregate_confidence: float
    image_name: str

class Reason(BaseModel):
    feature: str
    score: float
    explanation: str

class PredictionResponse(BaseModel):
    prob_fake: float
    label: JobLabel
    top_reasons: List[Reason]
    explain_html: str
    extracted_fields: Optional[ExtractedFields] = None
    ocr_meta: Optional[Dict[str, Any]] = None

class TextPredictionRequest(BaseModel):
    text: str
    title: Optional[str] = None
    company: Optional[str] = None
    email: Optional[str] = None
    salary: Optional[str] = None
    location: Optional[str] = None

class ImagePredictionRequest(BaseModel):
    extracted_fields: ExtractedFields
    image_name: Optional[str] = None
