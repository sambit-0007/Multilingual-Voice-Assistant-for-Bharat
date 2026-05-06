from pydantic import BaseModel
from typing import Optional, List


class TranscriptionResult(BaseModel):
    transcript: str
    language: str           # e.g. "hi", "or", "en"
    language_name: str      # e.g. "Hindi", "Odia", "English"
    confidence: float       # Whisper avg_logprob converted to 0-1
    duration_seconds: float


class RAGSource(BaseModel):
    filename: str
    page: int
    chunk_id: str
    relevance_score: float


class VoiceAskResponse(BaseModel):
    transcript: str
    language: str
    language_name: str
    answer_text: str
    sources: List[RAGSource]
    audio_base64: str       # base64-encoded MP3
    cache_hit: bool
    latency_ms: int


class IngestRequest(BaseModel):
    collection_name: str = "bharat_corpus"


class IngestResponse(BaseModel):
    status: str
    files_processed: int
    chunks_added: int
    collection_name: str


class HealthResponse(BaseModel):
    status: str
    whisper_loaded: bool
    chromadb_connected: bool
    redis_connected: bool
    groq_reachable: bool
    collection_doc_count: int


# Language display names
LANGUAGE_NAMES = {
    "hi": "Hindi",
    "or": "Odia",
    "en": "English",
}

# System prompts per language
SYSTEM_PROMPTS = {
    "hi": (
        "आप एक सहायक हैं जो केवल दिए गए संदर्भ से उत्तर देते हैं। "
        "हमेशा हिंदी में उत्तर दें। "
        "उत्तर 3 वाक्यों से अधिक नहीं होना चाहिए। "
        "सरल भाषा का प्रयोग करें। "
        "यदि संदर्भ में उत्तर नहीं है, तो कहें: 'मुझे इस बारे में जानकारी नहीं है।'"
    ),
    "or": (
        "ଆପଣ ଏକ ସହାୟକ ଯିଏ କେବଳ ଦିଆଯାଇଥିବା ସନ୍ଦର୍ଭରୁ ଉତ୍ତର ଦିଅନ୍ତି। "
        "ସର୍ବଦା ଓଡ଼ିଆରେ ଉତ୍ତର ଦିଅନ୍ତୁ। "
        "ଉତ୍ତର 3 ବାକ୍ୟର ଅଧିକ ହେବ ନାହିଁ। "
        "ଯଦି ଉତ୍ତର ନ ଜାଣନ୍ତି, କୁହନ୍ତୁ: 'ମୋର ଏ ବିଷୟରେ ଜ୍ଞାନ ନାହିଁ।'"
    ),
    "en": (
        "You are a helpful assistant that answers ONLY from the provided context. "
        "Always respond in English. "
        "Keep your answer to at most 3 sentences — brevity is essential for voice delivery. "
        "Use simple vocabulary suitable for all literacy levels. "
        "If the context does not contain the answer, say: 'I don't have information on that.'"
    ),
}