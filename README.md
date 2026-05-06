# Multilingual-Voice-Assistant-for-Bharat# Project 2: Multilingual Voice Assistant for Bharat

**Voice-in · Voice-out · Hindi · Odia · English**

A production-grade multilingual voice assistant targeting India's tier-2/tier-3 market.
Replaces all paid services with free/open-source alternatives.

---

## Free-Tier Substitutions (vs handbook defaults)

| Handbook (paid) | This project (free) |
|---|---|
| OpenAI Whisper API | `openai-whisper` local model |
| Cohere embed-multilingual | `intfloat/multilingual-e5-base` (sentence-transformers) |
| Pinecone | ChromaDB (local) |
| GPT-4o / Claude API | Groq API free tier (llama-3.3-70b-versatile) |
| ElevenLabs (English) | gTTS for all languages (free) — ElevenLabs optional |
| GPTCache (paid infra) | Redis + custom hash-based audio cache |

---

## Architecture

```
React Native (Expo)
    │  multipart POST /ask  (WAV audio)
    ▼
FastAPI Backend
    ├── Whisper large-v3  (local)  →  transcript + language code
    ├── Language Router   →  hi / or / en  (confidence gate 0.7)
    ├── RAG Retriever     →  ChromaDB + multilingual-e5-base
    ├── Groq LLM          →  3-sentence multilingual response
    └── TTS + Redis Cache →  gTTS audio → cached MP3
```

---

## File Structure

```
project2_voice_assistant/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI entrypoint
│   │   ├── api/
│   │   │   ├── voice.py         # POST /ask  (main pipeline)
│   │   │   ├── ingest.py        # POST /ingest  (corpus upload)
│   │   │   └── health.py        # GET /health
│   │   ├── core/
│   │   │   ├── config.py        # Settings via pydantic-settings
│   │   │   └── logging.py       # Logging config
│   │   ├── services/
│   │   │   ├── transcription.py # Whisper wrapper
│   │   │   ├── language.py      # Language detection + routing
│   │   │   ├── rag.py           # ChromaDB retrieval
│   │   │   ├── llm.py           # Groq LLM calls
│   │   │   ├── tts.py           # gTTS + ElevenLabs wrapper
│   │   │   └── cache.py         # Redis audio cache
│   │   └── models/
│   │       └── schemas.py       # Pydantic request/response models
│   ├── tests/
│   │   ├── test_transcription.py
│   │   ├── test_rag.py
│   │   └── test_pipeline.py
│   ├── requirements.txt
│   └── .env.example
├── frontend/                    # React Native Expo app
│   ├── App.tsx
│   ├── components/
│   │   ├── MicButton.tsx
│   │   ├── TranscriptDisplay.tsx
│   │   └── LanguageBadge.tsx
│   ├── services/
│   │   └── api.ts
│   ├── package.json
│   └── app.json
├── scripts/
│   ├── ingest_corpus.py         # CLI: load PDFs into ChromaDB
│   └── verify_setup.py          # Health check all services
├── data/
│   └── corpus/                  # Place your PDFs here
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
└── docs/
    └── latency_targets.md
```

---

## Quick Start

### 1. Clone and set up environment

```bash
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env — add your GROQ_API_KEY (free at console.groq.com)
```

### 2. Ingest your corpus

```bash
# Drop PDFs into data/corpus/
python scripts/ingest_corpus.py --corpus_dir data/corpus
```

### 3. Start backend

```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

### 4. Start Redis (for audio cache)

```bash
docker run -d -p 6379:6379 redis:alpine
```

### 5. Run frontend (Expo)

```bash
cd frontend
npm install
npx expo start
```

---

## Cost Estimate

| Component | Cost |
|---|---|
| Whisper (local) | Free |
| Groq API | Free tier: 14,400 req/day |
| gTTS | Free |
| ChromaDB | Free (local) |
| Redis | Free (local or free tier cloud) |
| ElevenLabs (optional) | ~$0.30/1000 chars |

> With Redis audio caching, 60%+ of TTS calls are served from cache.

---

## Latency Targets

| Stage | Target |
|---|---|
| Whisper transcription | 1–2s |
| RAG retrieval | < 0.5s |
| Groq LLM | 0.5–1.5s |
| TTS generation | 0.3–0.8s |
| Cache hit | < 50ms |
| **Total (cache miss)** | **< 4s** |
| **Total (cache hit)** | **< 2.5s** |