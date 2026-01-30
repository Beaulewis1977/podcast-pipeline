# Stack Research: Podcast Production Pipeline

## Recommended Stack

### Transcription
**faster-whisper** v1.1.0+
- Why: OpenAI Whisper implementation optimized with CTranslate2. 4x faster than original Whisper with same accuracy. Word-level timestamps included.
- Confidence: High
- Alternatives considered:
  - `openai-whisper`: Slower, more memory hungry
  - `whisperx`: Good but adds complexity with speaker diarization we don't need yet
  - Cloud APIs (AssemblyAI, Deepgram): Adds cost and latency for local-capable task

**Model recommendation:** `large-v3` for best accuracy, `medium` for faster processing during development.

### Video/Audio Processing
**FFmpeg** 6.1+ (via subprocess, not python-ffmpeg)
- Why: Industry standard, GPU encoding support (NVENC), handles all our formats
- Confidence: High
- Note: Use `subprocess.run()` not `os.system()`. Avoid python-ffmpeg wrappers — they lag behind FFmpeg features and obscure errors.

**pyloudnorm** 0.1.1+
- Why: ITU-R BS.1770-4 loudness measurement, needed for platform-specific normalization (-14 LUFS YouTube, -16 LUFS Spotify)
- Confidence: High

**pydub** 0.25.1+
- Why: Simple audio manipulation (silence detection, splitting). Good for filler word removal.
- Confidence: Medium — may not need if FFmpeg handles everything

### AI/LLM Integration
**google-genai** (Gemini SDK) 1.0+
- Why: Primary provider for video analysis. `gemini-3-pro-image-preview` handles video understanding well.
- Confidence: High

**openai** 1.60+ (for fallback)
- Why: GPT-4o as fallback provider
- Confidence: High

**httpx** 0.28+
- Why: For Kimi K2.5 API (Moonshot doesn't have official Python SDK, use their REST API)
- Confidence: High

**Provider abstraction pattern:**
```python
class AnalysisProvider(Protocol):
    async def analyze(self, video_path: Path, transcript: dict) -> AnalysisResult: ...
```

### UI Framework
**Streamlit** 1.42+
- Why: Fast to build, good for data apps, responsive design built-in, already familiar
- Confidence: High
- Note: 2025 releases added better video support and st.fragment for partial reruns

### CLI Framework
**Typer** 0.15+
- Why: Modern CLI with type hints, auto-generates help, works well with Pydantic
- Confidence: High
- Alternative: Click (Typer is built on Click anyway)

### Configuration & Validation
**Pydantic** 2.10+
- Why: Type-safe config, validation, JSON schema generation
- Confidence: High

**PyYAML** 6.0+
- Why: Human-readable config files
- Confidence: High

**python-dotenv** 1.0+
- Why: Load .env files for API keys
- Confidence: High

### Logging
**structlog** 24.4+
- Why: Structured JSON logging, better for debugging pipelines
- Confidence: High
- Alternative: loguru (simpler but less structured)

### Supporting Libraries
**rich** 13.9+
- Why: Pretty CLI output, progress bars, tables
- Confidence: High

**httpx** 0.28+
- Why: Modern async HTTP client for API calls
- Confidence: High

**tenacity** 9.0+
- Why: Retry logic with exponential backoff for API rate limits
- Confidence: High

## What NOT to Use

- **moviepy**: Slow, memory-heavy, FFmpeg wrapper that adds bugs. Use FFmpeg directly.
- **python-ffmpeg** / **ffmpeg-python**: Wrappers lag behind FFmpeg features. Use subprocess.
- **whisper** (original): Use faster-whisper instead, 4x speed improvement.
- **gradio**: Good for ML demos but Streamlit better for production dashboards.
- **langchain**: Overkill for our simple provider switching. Roll our own abstraction.

## Complete requirements.txt

```
# Core
faster-whisper>=1.1.0
pyloudnorm>=0.1.1
pydub>=0.25.1

# AI Providers
google-genai>=1.0.0
openai>=1.60.0
httpx>=0.28.0

# CLI & Config
typer>=0.15.0
pydantic>=2.10.0
pyyaml>=6.0.0
python-dotenv>=1.0.0

# UI
streamlit>=1.42.0

# Utilities
structlog>=24.4.0
rich>=13.9.0
tenacity>=9.0.0
```

## Version Verification Notes
- faster-whisper: Verified via PyPI (1.1.1 latest as of Jan 2025)
- Streamlit: Verified via docs.streamlit.io/release-notes (1.42 in Jan 2025)
- Pydantic: Verified (2.10.x current)
- Other versions based on PyPI latest stable releases
