# Podcast Pipeline

AI-powered podcast production pipeline for multi-platform content.

[![CI](https://github.com/Beaulewis1977/podcast-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/Beaulewis1977/podcast-pipeline/actions/workflows/ci.yml)
[![Security](https://github.com/Beaulewis1977/podcast-pipeline/actions/workflows/security.yml/badge.svg)](https://github.com/Beaulewis1977/podcast-pipeline/actions/workflows/security.yml)

## Overview

Transform raw podcast recordings into publication-ready content for YouTube, Spotify, Apple Podcasts, TikTok, Instagram, LinkedIn, Twitter/X, and Facebook. AI handles transcription, filler word removal, marketing copy generation, and thumbnail suggestions. Humans make final creative decisions through a web-based review interface.

## Features

- **Multi-track audio processing** - Handle 3+ separate microphone tracks
- **AI-powered transcription** - Word-level timestamps with faster-whisper
- **Automatic filler removal** - Detect and remove "um", "uh", "like", etc.
- **Platform-specific exports** - Correct formats, loudness, and aspect ratios
- **AI content suggestions** - Viral clips, thumbnails, titles, marketing copy
- **Web review interface** - Approve/edit all AI suggestions before export

## Quick Start

### Prerequisites

- Python 3.12+
- FFmpeg 6.1+
- GPU recommended for faster transcription

### Installation

```bash
# Clone the repository
git clone https://github.com/Beaulewis1977/podcast-pipeline.git
cd podcast-pipeline

# Install dependencies
uv sync

# Copy environment template
cp .env.example .env
# Edit .env with your API keys

# Run the CLI
uv run podcast-pipeline --help
```

### Usage

```bash
# Create a new job from a video file
uv run podcast-pipeline new /path/to/recording.mp4

# Check job status
uv run podcast-pipeline status <job-id>

# Run pipeline stages
uv run podcast-pipeline run <job-id>

# Launch review UI
uv run podcast-pipeline review <job-id>
```

## Development

```bash
# Install dev dependencies
uv sync --dev

# Run linting
uv run ruff check .
uv run ruff format .

# Run type checking
uv run mypy src/

# Run tests
uv run pytest

# Install pre-commit hooks
pre-commit install
pre-commit install --hook-type pre-push
pre-commit install --hook-type commit-msg
```

## Configuration

See [`.env.example`](.env.example) for required environment variables.

### Required

- `GEMINI_API_KEY` - Google Gemini API for video analysis

### Optional

- `KIMI_API_KEY` - Moonshot Kimi (fallback)
- `OPENAI_API_KEY` - OpenAI (fallback)
- `YOUTUBE_API_KEY` - YouTube trend research

## Documentation

- [CLAUDE.md](CLAUDE.md) - Development guidelines
- [.planning/](.planning/) - Project planning and roadmap

## License

MIT
