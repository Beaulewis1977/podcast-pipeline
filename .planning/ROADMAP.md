# Roadmap: Podcast Pipeline

**Created:** 2026-01-29
**Milestone:** v1.0
**Phases:** 6
**Requirements:** 64 mapped

## Overview

This roadmap transforms raw podcast recordings into multi-platform content through a 6-phase build. Each phase delivers a testable capability, following the research-recommended build order: Foundation, Ingest/Transcribe, Analysis, Research, Review UI, and Render. The pipeline enables AI-suggested edits with human approval, producing content for YouTube, Spotify, Apple Podcasts, TikTok, Instagram, LinkedIn, Twitter, and Facebook.

---

## Phases

### Phase 1: Foundation and CLI

**Goal:** User can create jobs, run pipeline stages, and track progress via command line

**Dependencies:** None (foundational)

**Requirements:**
- CLI-01: CLI command to create new job from video file
- CLI-02: CLI command to run pipeline stages
- CLI-03: CLI command to check job status
- CLI-04: CLI command to launch review UI
- CLI-05: Pipeline is resumable from any stage
- CLI-06: Pipeline writes state after each stage completion
- CLI-07: User can toggle features on/off per job (captions, graphics, cuts)
- CLI-08: Pipeline has configurable retry logic for API failures
- CLI-09: Pipeline logs all operations (structured JSON logging)

**Success Criteria:**
1. User can run `podcast-pipeline new video.mp4` and see a job directory created with config files
2. User can run `podcast-pipeline status <job-id>` and see which stages are complete/pending
3. User can kill the process mid-stage, restart, and have it resume from the last completed stage
4. All operations are logged to a structured JSON file that can be filtered and searched

**Plans:** 4-5 (job model, config system, CLI commands, state machine, logging)

---

### Phase 2: Ingest and Transcribe

**Goal:** User can ingest a video file and get audio-processed tracks with full transcripts

**Dependencies:** Phase 1 (job structure, CLI)

**Requirements:**
- AUDIO-01: Pipeline extracts audio from video input
- AUDIO-02: Pipeline handles multi-track audio (configurable number of tracks, starting with 3)
- AUDIO-03: Pipeline syncs separate audio tracks with video using waveform matching
- AUDIO-04: Pipeline detects filler words (um, uh, like, you know, basically, actually)
- AUDIO-05: Pipeline auto-removes detected filler words with configurable padding
- AUDIO-06: User can review and override filler word cuts
- AUDIO-07: Pipeline normalizes audio to platform-specific loudness (-14 LUFS YouTube, -16 LUFS Spotify/Apple)
- AUDIO-08: Pipeline applies noise reduction to remove background hum/AC noise
- AUDIO-09: Pipeline normalizes each track independently before mixing (for multi-track)
- TRANS-01: Pipeline generates full transcript with word-level timestamps
- TRANS-02: Transcript includes confidence scores per word
- TRANS-03: Pipeline exports transcript as plain text (.txt)
- TRANS-04: Pipeline exports transcript as SRT subtitles
- TRANS-05: Pipeline exports transcript as VTT subtitles
- VIDEO-01: Pipeline extracts metadata (duration, resolution, codec, audio channels)
- VIDEO-02: Pipeline creates low-res proxy for AI analysis
- VIDEO-03: Pipeline applies basic auto color correction (white balance, exposure)
- VIDEO-04: Pipeline detects extended silences/dead air
- VIDEO-05: Pipeline removes dead air segments automatically

**Success Criteria:**
1. User ingests a multi-track video and gets separate audio files per track, plus a mixed master
2. User sees a transcript.json with word-level timestamps and confidence scores, plus .txt/.srt/.vtt exports
3. User can compare original vs. filler-removed audio and hear "um"/"uh" removed with smooth transitions
4. User sees video metadata extracted and a proxy video file created for AI analysis
5. Dead air segments are marked in the job state, ready for review

**Plans:** 5 (FFmpeg ingest, audio processing, Whisper transcription, filler detection, video proxy)

---

### Phase 3: AI Analysis

**Goal:** User receives AI-generated suggestions for cuts, clips, thumbnails, and marketing copy

**Dependencies:** Phase 2 (transcript, proxy video, audio analysis)

**Requirements:**
- AI-01: AI provider abstraction allows switching between Gemini, Kimi, OpenAI
- AI-02: Pipeline uses Gemini 3 Pro as primary analysis provider
- AI-03: Pipeline falls back to Kimi K2.5 on Gemini failure
- AI-04: AI identifies 3-5 viral clip candidates per episode
- AI-05: AI scores each clip candidate for virality (1-10)
- AI-06: AI suggests hook text for each clip
- AI-07: AI extracts 3-5 thumbnail frame candidates
- AI-08: AI suggests text overlay for each thumbnail candidate
- AI-09: AI generates 3 YouTube title options (under 70 chars)
- AI-10: AI generates platform-specific descriptions (YouTube, Spotify, Apple, LinkedIn, TikTok, Twitter)
- AI-11: AI generates platform-specific hashtags
- AI-12: AI extracts episode summary and topics
- VIDEO-06: AI analyzes video to identify boring/tangent sections
- VIDEO-07: User reviews and approves content cuts before application

**Success Criteria:**
1. User sees 3-5 viral clip candidates with timestamps, virality scores, and hook text in job output
2. User sees 3-5 thumbnail frame candidates with suggested text overlays
3. User sees 3 title options and platform-specific descriptions/hashtags for all 6 platforms
4. If Gemini API fails, the pipeline automatically retries with Kimi and logs the fallback
5. AI-identified boring/tangent sections are marked for review (not auto-applied)

**Plans:** 4-5 (provider abstraction, video analysis, content extraction, marketing copy generation)

---

### Phase 4: Research Integration

**Goal:** User receives competitive insights that inform AI suggestions for titles and thumbnails

**Dependencies:** Phase 3 (AI analysis framework)

**Requirements:**
- RSRCH-01: Pipeline queries YouTube Data API for top education podcast videos
- RSRCH-02: Pipeline analyzes title patterns in top-performing content
- RSRCH-03: Pipeline analyzes thumbnail patterns in top-performing content
- RSRCH-04: Pipeline surfaces research insights in review UI
- RSRCH-05: Research informs AI suggestions for titles and thumbnails

**Success Criteria:**
1. User can run research stage and see top 20 education podcast videos with view counts and titles
2. User sees pattern analysis showing common title structures and thumbnail characteristics
3. AI title suggestions reference successful patterns (e.g., "Uses number format like 87% of top videos")
4. Research insights are stored in job directory for review UI consumption

**Plans:** 3-4 (YouTube API client, pattern analysis, insight integration)

---

### Phase 5: Review Dashboard

**Goal:** User can review all AI suggestions, approve/edit cuts, select clips, and configure exports via web UI

**Dependencies:** Phase 2 (transcripts, filler cuts), Phase 3 (AI suggestions), Phase 4 (research insights)

**Requirements:**
- UI-01: Web UI displays video preview with timeline
- UI-02: Web UI shows visual markers for proposed cuts
- UI-03: Web UI allows reviewing and approving filler cuts
- UI-04: Web UI allows reviewing and approving content cuts
- UI-05: Web UI allows previewing clips before/after cuts
- UI-06: Web UI displays viral clip candidates for selection
- UI-07: User can select which clips to export
- UI-08: User can choose crop ratio per clip (16:9, 9:16, 1:1)
- UI-09: Web UI displays thumbnail candidates in grid
- UI-10: User can select thumbnails (multiple for A/B testing)
- UI-11: User can edit thumbnail text overlay suggestions
- UI-12: Web UI has tabs for each platform's marketing copy
- UI-13: User can edit marketing copy with character count warnings
- UI-14: Web UI shows research insights as hints
- UI-15: Web UI has export settings panel (platforms, quality)
- UI-16: Web UI shows render progress
- UI-17: Web UI persists state (can close and resume)
- UI-18: Web UI works on mobile (responsive design)

**Success Criteria:**
1. User opens review UI and sees video preview with timeline showing filler cuts and content cuts as colored markers
2. User can click a cut marker, preview before/after, and approve or reject with one click
3. User can browse viral clips, select 3 for export, and choose 9:16 for TikTok vs 1:1 for LinkedIn
4. User can edit AI-generated marketing copy and see character count warnings (e.g., "280 chars for Twitter")
5. User can close browser, reopen, and find all selections preserved

**Plans:** 5 (video preview, cut review, clip selection, marketing editor, export config)

---

### Phase 6: Render and Export

**Goal:** User exports approved content to all selected platforms with correct formats, captions, and graphics

**Dependencies:** Phase 5 (approved cuts, clip selections, marketing copy, export config)

**Requirements:**
- EXPORT-01: Pipeline exports YouTube video (MP4, H.264, -14 LUFS, faststart)
- EXPORT-02: Pipeline exports YouTube thumbnail (1280x720)
- EXPORT-03: Pipeline exports Spotify audio (MP3 320kbps, -16 LUFS, ID3 tags)
- EXPORT-04: Pipeline exports Apple Podcasts audio (M4A AAC, -16 LUFS, chapters)
- EXPORT-05: Pipeline exports TikTok vertical clips (9:16, under 60s, -14 LUFS)
- EXPORT-06: Pipeline exports Instagram Reels vertical clips (9:16)
- EXPORT-07: Pipeline exports YouTube Shorts vertical clips (9:16)
- EXPORT-08: Pipeline exports LinkedIn clips (1:1 square, under 10 min)
- EXPORT-09: Pipeline exports Twitter/X clips (16:9, under 2:20)
- EXPORT-10: Pipeline exports Facebook clips
- EXPORT-11: User can select which platforms to export for each job
- EXPORT-12: Pipeline generates marketing copy document with all platform text
- GRAPH-01: Pipeline generates burned-in captions with configurable styles
- GRAPH-02: User can customize caption appearance (font, size, color, position)
- GRAPH-03: Pipeline generates speaker name lower thirds
- GRAPH-04: User can configure lower third timing and style
- GRAPH-05: Pipeline generates episode title card graphics
- GRAPH-06: User can customize title card template

**Success Criteria:**
1. User runs export and gets YouTube MP4 with burned-in captions, lower thirds, and title card
2. User gets Spotify MP3 and Apple M4A with correct loudness and metadata
3. User gets 3 TikTok clips (9:16, under 60s each) with captions burned in
4. User gets a marketing_copy.md file with all platform descriptions, hashtags, and titles
5. Export progress shows in review UI with estimated time remaining

**Plans:** 5 (full-length exports, clip exports, graphics rendering, caption burning, marketing document)

---

## Coverage Validation

| Category | Requirements | Mapped | Coverage |
|----------|--------------|--------|----------|
| Audio Processing | 9 | 9 | 100% |
| Transcription | 5 | 5 | 100% |
| Video Processing | 7 | 7 | 100% |
| Captions & Graphics | 6 | 6 | 100% |
| AI Analysis | 12 | 12 | 100% |
| Research | 5 | 5 | 100% |
| Platform Exports | 12 | 12 | 100% |
| Review UI | 18 | 18 | 100% |
| CLI & Workflow | 9 | 9 | 100% |

**Total: 64/64 requirements mapped (100%)**

---

## Phase Summary

| Phase | Name | Requirements | Est. Plans |
|-------|------|--------------|------------|
| 1 | Foundation and CLI | 9 | 4-5 |
| 2 | Ingest and Transcribe | 19 | 5 |
| 3 | AI Analysis | 14 | 4-5 |
| 4 | Research Integration | 5 | 3-4 |
| 5 | Review Dashboard | 18 | 5 |
| 6 | Render and Export | 18 | 5 |

---

*Roadmap created: 2026-01-29*
*Last updated: 2026-01-29*
