from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    ## LLM
    groq_api_key: str
    groq_model:str="llama-3.3-70b-versatile"

    ## Optional Elevenlabs
    elevenlabs_api_key: str = ""
    elevenlabs_voice_id:str = ""

    ##Redis
    redis_url:str = "redis://localhost:6379"
    cache_ttl_seconds:int=86400

    ## Whisper
    whisper_model:str="base"
    whisper_device:str="cpu"

    ## RAG
    chroma_persist_dir:str="./chroma_db"
    embedding_model:str="intfloat/multilingual-e5-base"
    rag_top_k:int=5
    chunk_size:int = 500
    chunk_overlap:int=40

    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    allowed_origins: str = "http://localhost:19006,http://localhost:3000"

    # Languages
    supported_languages: str = "hi,or,en"
    whisper_confidence_threshold: float = 0.7

    @property
    def allowed_origins_list(self) -> List[str]:
        return [o.strip() for o in self.allowed_origins.split(",")]

    @property
    def supported_languages_list(self) -> List[str]:
        return [l.strip() for l in self.supported_languages.split(",")]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()

