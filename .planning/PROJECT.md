# Podcast Pipeline

## What This Is

An AI-powered production pipeline for a 3-host education podcast by Oklahoma teachers. Takes raw video recordings with multi-track audio and produces publication-ready content for all major platforms — YouTube, Spotify, Apple Podcasts, TikTok, Instagram Reels, YouTube Shorts, LinkedIn, Twitter/X, and Facebook. AI handles the tedious work (filler removal, transcription, marketing copy, thumbnail suggestions), humans make the final creative decisions through a web-based review interface.

## Core Value

Turn a raw podcast recording into multi-platform content without touching editing software or writing marketing copy manually.

## Requirements

### Validated

(None yet — ship to validate)

### Active

- [ ] Ingest raw video with multi-track audio (3 separate mic tracks)
- [ ] Auto-sync video and audio tracks using waveform matching
- [ ] Detect and remove filler words (um, uh, like, you know)
- [ ] Identify boring/dead sections for review and removal
- [ ] Normalize audio loudness per platform specs
- [ ] Apply noise reduction to audio
- [ ] Basic video color correction
- [ ] Generate word-level transcript with timestamps
- [ ] Burn captions into video (configurable styles)
- [ ] Add simple graphics (episode title, speaker name lower-thirds)
- [ ] Extract thumbnail frame candidates from video
- [ ] Suggest thumbnail text overlays based on content
- [ ] Research top-performing education podcasts for title/thumbnail patterns
- [ ] Generate platform-optimized titles (3-5 options)
- [ ] Generate marketing copy for each platform
- [ ] Identify 3-5 viral clip candidates (AI-suggested)
- [ ] Allow manual timestamp marking for clips
- [ ] Export vertical clips for TikTok/Reels/Shorts (9:16)
- [ ] Export full episode for YouTube (original aspect ratio)
- [ ] Export audio-only for Spotify (MP3, proper loudness)
- [ ] Export audio-only for Apple Podcasts (M4A with chapters)
- [ ] Export square clips for LinkedIn (1:1)
- [ ] Export clips for Twitter/X
- [ ] Export transcript in multiple formats (TXT, SRT, VTT)
- [ ] Web UI for reviewing all AI suggestions
- [ ] Web UI works on mobile (responsive)
- [ ] Toggle features on/off (captions, graphics, cuts)
- [ ] Persist review state (can close and resume)
- [ ] CLI for running pipeline and automation
- [ ] Pipeline is resumable (can stop and continue from any stage)

### Out of Scope

- B-roll insertion — requires footage library, defer to v2
- Full AI thumbnail generation — defer to v2, start with frame extraction
- Auto-upload to platforms — defer to v2, just prepare files for now
- Multi-camera switching — starting with single camera setup
- Live streaming — post-production only
- Episode scheduling/calendar — just process what's given
- Analytics integration — future feature

## Context

**The Podcast:**
- 3 hosts, all current/former Oklahoma teachers (public and private school experience)
- Topic: Education, teaching, parenting, child psychology
- Format: Semi-scripted (topic-driven but free-flowing discussion)
- Recording setup: Single camera + 3 separate microphones (likely via Zoom PodTrak P4 or similar)

**Target Platforms:**
- YouTube (full episodes, long-form)
- Spotify (audio feed)
- Apple Podcasts (audio feed with chapters)
- TikTok (vertical short clips)
- Instagram Reels (vertical short clips)
- YouTube Shorts (vertical short clips)
- LinkedIn (professional education audience)
- Twitter/X (clips)
- Facebook (education community)

**Design Philosophy:**
- AI suggests, humans decide — every automated edit can be reviewed and overridden
- Research-informed — AI looks at what's working in the education podcast niche
- Simple over clever — no over-engineering, add complexity when needed
- Resumable — pipeline can stop and resume from any stage

**Technical Environment:**
- Python 3.12+
- FFmpeg for video/audio processing
- faster-whisper for transcription
- Gemini 3 Pro for video analysis (with fallbacks to Kimi, OpenAI)
- Streamlit for review UI

## Constraints

- **Tech Stack**: Python, FFmpeg, Streamlit — already decided in design doc
- **AI Provider**: Gemini as primary (video understanding), with fallback providers
- **Local Processing**: Whisper runs locally (GPU), video AI uses cloud APIs
- **Human Review**: All content cuts, clip selections, and marketing copy require approval before final render

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| Multi-track audio support | 3 hosts need individual mic control for normalization and editing | — Pending |
| Frame extraction over AI generation for v1 thumbnails | Simpler to implement, AI generation adds API costs | — Pending |
| Streamlit for review UI | Already familiar, fast to build, responsive for mobile | — Pending |
| Research-based title/thumbnail suggestions | Education podcast niche has specific patterns that work | — Pending |
| Toggleable features | Users can enable/disable captions, graphics, cuts per export | — Pending |

---
*Last updated: 2026-01-29 after initialization*
