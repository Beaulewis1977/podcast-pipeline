# Architecture Research: Podcast Production Pipeline

## System Overview

A staged pipeline that processes raw podcast recordings through discrete phases: ingest, transcribe, analyze, research, review, render. Each stage reads from and writes to a job directory, enabling resumability and debugging.

```
Raw Video ─► INGEST ─► TRANSCRIBE ─► ANALYZE ─► REVIEW ─► RENDER ─► Outputs
                           │            │          ▲
                           │            │          │
                       RESEARCH ────────┴──────────┘
```

## Core Components

### Job Manager
- **Purpose**: Orchestrates pipeline execution, tracks state, handles failures
- **Inputs**: Video file path, job config
- **Outputs**: Updates to state.json, triggers stages
- **Dependencies**: All stages
- **Pattern**: Finite state machine (PENDING → RUNNING → WAITING → COMPLETE/FAILED)

### Stage: Ingest
- **Purpose**: Extract metadata, audio, create analysis proxy
- **Inputs**: Raw video file (MP4, MOV, MKV)
- **Outputs**:
  - `metadata.json` — FFprobe output (duration, resolution, codecs, audio tracks)
  - `audio.wav` — Extracted audio (16kHz mono for Whisper)
  - `audio_tracks/` — Individual tracks if multi-track
  - `proxy.mp4` — Low-res proxy for AI analysis (720p, CRF 30)
- **Dependencies**: FFmpeg
- **Failure modes**: Unsupported codec, corrupted file, disk full

### Stage: Transcribe
- **Purpose**: Speech-to-text with word timestamps, filler detection
- **Inputs**: `audio.wav` from Ingest
- **Outputs**:
  - `transcript.json` — Full transcript with word-level timestamps
  - `filler_cuts.json` — Detected filler words to remove
  - `speakers.json` — Speaker segments (if diarization enabled)
- **Dependencies**: faster-whisper, GPU (optional but 10x faster)
- **Failure modes**: OOM on long files, language detection wrong

### Stage: Analyze
- **Purpose**: AI analyzes content for cuts, clips, thumbnails, marketing
- **Inputs**: `proxy.mp4`, `transcript.json`
- **Outputs**:
  - `analysis.json` — Complete AI analysis result
    - Content cuts (boring sections)
    - Viral clips (engaging moments)
    - Thumbnail candidates
    - Marketing copy drafts
- **Dependencies**: Gemini API (primary), Kimi/OpenAI (fallback)
- **Failure modes**: API rate limit, quota exceeded, timeout

### Stage: Research
- **Purpose**: Analyze top-performing content in niche
- **Inputs**: Topics from `analysis.json`
- **Outputs**:
  - `research.json` — Trend analysis
    - Top videos in niche
    - Title patterns that work
    - Thumbnail styles
    - Hashtag trends
- **Dependencies**: YouTube Data API, Spotify API (optional)
- **Failure modes**: API quota, no relevant results
- **Note**: Can run in parallel with Analyze

### Stage: Review (UI)
- **Purpose**: Human reviews and approves AI suggestions
- **Inputs**: All previous stage outputs
- **Outputs**:
  - `review_state.json` — Human decisions
    - Approved cuts
    - Selected clips
    - Chosen thumbnails
    - Edited marketing copy
    - Export settings
- **Dependencies**: Streamlit, web browser
- **Failure modes**: None (human interactive)

### Stage: Render
- **Purpose**: Produce final exports for all platforms
- **Inputs**: Original video, `review_state.json`
- **Outputs**:
  - `output/youtube/` — Full episode MP4, thumbnail
  - `output/spotify/` — Audio MP3 with metadata
  - `output/apple/` — M4A with chapters
  - `output/clips/` — Vertical clips for each platform
  - `output/transcripts/` — TXT, SRT, VTT
  - `output/marketing/` — Copy document
- **Dependencies**: FFmpeg, pyloudnorm
- **Failure modes**: Disk full, FFmpeg encoding error

## Data Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                         JOB DIRECTORY                           │
│  jobs/{job_id}/                                                 │
│  ├── state.json          ◄── Job Manager updates               │
│  ├── config.json         ◄── Job-specific settings             │
│  ├── input/                                                     │
│  │   └── raw.mp4         ◄── Original (symlink or copy)        │
│  ├── intermediate/                                              │
│  │   ├── metadata.json   ◄── Ingest                            │
│  │   ├── audio.wav       ◄── Ingest                            │
│  │   └── proxy.mp4       ◄── Ingest                            │
│  ├── analysis/                                                  │
│  │   ├── transcript.json ◄── Transcribe                        │
│  │   ├── filler_cuts.json◄── Transcribe                        │
│  │   ├── analysis.json   ◄── Analyze                           │
│  │   └── research.json   ◄── Research                          │
│  ├── review/                                                    │
│  │   └── review_state.json ◄── Review UI                       │
│  └── output/             ◄── Render                            │
└─────────────────────────────────────────────────────────────────┘
```

## State Management

### State File Schema
```json
{
  "job_id": "2026-01-29_episode-47",
  "status": "waiting_review",
  "stages": {
    "ingest": {"status": "complete", "started_at": "...", "completed_at": "..."},
    "transcribe": {"status": "complete", "...": "..."},
    "analyze": {"status": "complete", "provider": "gemini", "...": "..."},
    "research": {"status": "complete", "...": "..."},
    "review": {"status": "waiting"},
    "render": {"status": "pending"}
  },
  "error": null
}
```

### Status Values
- `pending` — Not started
- `running` — In progress
- `complete` — Finished successfully
- `waiting` — Waiting for human input
- `failed` — Error occurred (see `error` field)
- `skipped` — User chose to skip

### Resumability Pattern
```python
def run_stage(job: Job, stage: Stage):
    if job.stages[stage.name].status == "complete":
        return  # Already done

    job.stages[stage.name].status = "running"
    job.save()

    try:
        result = stage.run(job)
        job.stages[stage.name].status = "complete"
        job.stages[stage.name].completed_at = now()
    except Exception as e:
        job.stages[stage.name].status = "failed"
        job.error = str(e)

    job.save()
```

## Build Order

Based on dependencies, recommended implementation order:

### Phase 1: Foundation
1. Job directory structure and state management
2. Config loading (Pydantic models)
3. CLI skeleton (Typer)
4. Logging setup (structlog)

### Phase 2: Ingest + Transcribe
5. FFmpeg wrapper (subprocess-based)
6. Ingest stage (metadata, audio extraction, proxy)
7. Whisper integration (faster-whisper)
8. Filler word detection
9. Transcribe stage complete

### Phase 3: Analysis
10. Provider abstraction (Protocol class)
11. Gemini provider implementation
12. Kimi provider (fallback)
13. Analysis prompt engineering
14. Analyze stage complete

### Phase 4: Research (Optional)
15. YouTube Data API client
16. Trend analysis logic
17. Research stage complete

### Phase 5: Review UI
18. Streamlit app structure
19. Video preview component
20. Cuts review component
21. Clips selection component
22. Thumbnails component
23. Marketing copy editor
24. State persistence

### Phase 6: Render
25. Platform spec definitions
26. Cut application logic
27. Audio processing (loudness, noise)
28. Video encoding per platform
29. Clip extraction
30. Transcript export
31. Render stage complete

## Patterns to Follow

### Provider Pattern
```python
from typing import Protocol

class AnalysisProvider(Protocol):
    async def analyze(self, video_path: Path, transcript: dict) -> AnalysisResult:
        ...

class GeminiProvider:
    def __init__(self, model: str = "gemini-3-pro-image-preview"):
        self.client = genai.GenerativeModel(model)

    async def analyze(self, video_path: Path, transcript: dict) -> AnalysisResult:
        # Implementation
        ...
```

### Stage Pattern
```python
from abc import ABC, abstractmethod

class Stage(ABC):
    name: str

    @abstractmethod
    def run(self, job: Job) -> StageResult:
        ...

    def should_run(self, job: Job) -> bool:
        return job.stages[self.name].status != "complete"
```

### FFmpeg Wrapper Pattern
```python
def run_ffmpeg(args: list[str], timeout: int = 3600) -> subprocess.CompletedProcess:
    """Run FFmpeg with proper error handling."""
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"] + args
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if result.returncode != 0:
        raise FFmpegError(result.stderr)
    return result
```

## Patterns to Avoid

- **Global state**: Each job should be independent
- **In-memory only**: Always persist to disk for resumability
- **Blocking UI**: Long operations should show progress
- **Hardcoded paths**: Use config for all paths
- **os.system()**: Use subprocess.run() with proper error handling
- **Bare except**: Catch specific exceptions
- **Monolithic stages**: Each stage should do one thing
- **Sync AI calls in UI**: Use async/threading for responsiveness
