# Research Summary: Podcast Production Pipeline

## Executive Summary

Building an AI-powered podcast production pipeline is well-supported by mature tooling. The core stack (FFmpeg, faster-whisper, Streamlit) is battle-tested. AI video analysis (Gemini) is the newest component and requires provider abstraction for reliability.

## Recommended Stack

| Component | Choice | Confidence |
|-----------|--------|------------|
| Transcription | faster-whisper 1.1+ (large-v3) | High |
| Video/Audio | FFmpeg 6.1+ via subprocess | High |
| Loudness | pyloudnorm 0.1.1+ | High |
| AI Primary | Gemini 3 Pro (gemini-3-pro-image-preview) | High |
| AI Fallback | Kimi K2.5, OpenAI GPT-4o | High |
| UI | Streamlit 1.42+ | High |
| CLI | Typer 0.15+ | High |
| Config | Pydantic 2.10+ | High |

**Avoid:** moviepy, python-ffmpeg wrappers, original whisper, langchain

## Feature Priorities

### Must Have (v1)
1. Filler word removal (automatic)
2. Audio normalization per platform
3. Full transcript with timestamps
4. Multi-platform export (YouTube, Spotify, Apple)
5. Web review UI
6. Resumable pipeline

### Should Have (v1)
7. Content cut suggestions (AI, human review)
8. Viral clip detection
9. Burned-in captions
10. Thumbnail frame extraction
11. Marketing copy generation
12. Vertical clip export

### Defer to v2
- Full AI thumbnail generation
- B-roll insertion
- Auto-upload to platforms
- Multi-camera switching

## Architecture Highlights

**6-Stage Pipeline:**
```
INGEST → TRANSCRIBE → ANALYZE → RESEARCH → REVIEW → RENDER
                         ↑          │
                         └──────────┘ (parallel)
```

**Key Patterns:**
- Job directory for all artifacts (resumable)
- Provider abstraction for AI (swappable)
- State machine for job lifecycle
- FFmpeg via subprocess (not wrappers)

**Build Order:**
1. Foundation (job structure, config, CLI)
2. Ingest + Transcribe (FFmpeg, Whisper)
3. Analysis (Gemini + fallbacks)
4. Research (optional, parallel)
5. Review UI (Streamlit)
6. Render (platform exports)

## Critical Pitfalls to Avoid

| Pitfall | Prevention | Phase |
|---------|------------|-------|
| FFmpeg command injection | Use subprocess with lists | 1 |
| Whisper OOM on long files | VAD filter, chunking | 2 |
| API rate limits | Retry + fallback chain | 3 |
| Audio/video sync drift | Re-mux after processing | 6 |
| Wrong loudness (peak vs LUFS) | Use pyloudnorm | 2, 6 |
| Non-resumable state | Write state after each stage | 1 |

## Competitor Differentiation

Our tool differs from Descript, Opus Clip, etc. by:
1. **Research-informed suggestions** — analyzing what works in the education podcast niche
2. **Human-in-the-loop** — AI suggests, humans decide
3. **Multi-track audio** — individual control per host (3 mics)
4. **Self-hosted** — no subscription, run locally
5. **Open pipeline** — can add/swap AI providers

## Platform Specs Summary

| Platform | Format | Loudness | Notes |
|----------|--------|----------|-------|
| YouTube | MP4 H.264 | -14 LUFS | faststart, yuv420p |
| Spotify | MP3 320k | -16 LUFS | ID3 tags required |
| Apple | M4A AAC | -16 LUFS | Chapters optional |
| TikTok | MP4 9:16 | -14 LUFS | Max 60s, smart crop |
| LinkedIn | MP4 1:1 | -14 LUFS | Max 10 min |

## Next Steps

1. Proceed to requirements definition using FEATURES.md categories
2. Map requirements to phases following ARCHITECTURE.md build order
3. Apply PITFALLS.md prevention strategies in each phase plan
