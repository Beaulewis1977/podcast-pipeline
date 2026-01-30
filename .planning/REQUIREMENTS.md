# Requirements: Podcast Pipeline

**Defined:** 2026-01-29
**Core Value:** Turn a raw podcast recording into multi-platform content without touching editing software or writing marketing copy manually.

## v1 Requirements

Requirements for initial release. Each maps to roadmap phases.

### Audio Processing

- [ ] **AUDIO-01**: Pipeline extracts audio from video input
- [ ] **AUDIO-02**: Pipeline handles multi-track audio (configurable number of tracks, starting with 3)
- [ ] **AUDIO-03**: Pipeline syncs separate audio tracks with video using waveform matching
- [ ] **AUDIO-04**: Pipeline detects filler words (um, uh, like, you know, basically, actually)
- [ ] **AUDIO-05**: Pipeline auto-removes detected filler words with configurable padding
- [ ] **AUDIO-06**: User can review and override filler word cuts
- [ ] **AUDIO-07**: Pipeline normalizes audio to platform-specific loudness (-14 LUFS YouTube, -16 LUFS Spotify/Apple)
- [ ] **AUDIO-08**: Pipeline applies noise reduction to remove background hum/AC noise
- [ ] **AUDIO-09**: Pipeline normalizes each track independently before mixing (for multi-track)

### Transcription

- [ ] **TRANS-01**: Pipeline generates full transcript with word-level timestamps
- [ ] **TRANS-02**: Transcript includes confidence scores per word
- [ ] **TRANS-03**: Pipeline exports transcript as plain text (.txt)
- [ ] **TRANS-04**: Pipeline exports transcript as SRT subtitles
- [ ] **TRANS-05**: Pipeline exports transcript as VTT subtitles

### Video Processing

- [ ] **VIDEO-01**: Pipeline extracts metadata (duration, resolution, codec, audio channels)
- [ ] **VIDEO-02**: Pipeline creates low-res proxy for AI analysis
- [ ] **VIDEO-03**: Pipeline applies basic auto color correction (white balance, exposure)
- [ ] **VIDEO-04**: Pipeline detects extended silences/dead air
- [ ] **VIDEO-05**: Pipeline removes dead air segments automatically
- [ ] **VIDEO-06**: AI analyzes video to identify boring/tangent sections
- [ ] **VIDEO-07**: User reviews and approves content cuts before application

### Captions & Graphics

- [ ] **GRAPH-01**: Pipeline generates burned-in captions with configurable styles
- [ ] **GRAPH-02**: User can customize caption appearance (font, size, color, position)
- [ ] **GRAPH-03**: Pipeline generates speaker name lower thirds
- [ ] **GRAPH-04**: User can configure lower third timing and style
- [ ] **GRAPH-05**: Pipeline generates episode title card graphics
- [ ] **GRAPH-06**: User can customize title card template

### AI Analysis

- [ ] **AI-01**: AI provider abstraction allows switching between Gemini, Kimi, OpenAI
- [ ] **AI-02**: Pipeline uses Gemini 3 Pro as primary analysis provider
- [ ] **AI-03**: Pipeline falls back to Kimi K2.5 on Gemini failure
- [ ] **AI-04**: AI identifies 3-5 viral clip candidates per episode
- [ ] **AI-05**: AI scores each clip candidate for virality (1-10)
- [ ] **AI-06**: AI suggests hook text for each clip
- [ ] **AI-07**: AI extracts 3-5 thumbnail frame candidates
- [ ] **AI-08**: AI suggests text overlay for each thumbnail candidate
- [ ] **AI-09**: AI generates 3 YouTube title options (under 70 chars)
- [ ] **AI-10**: AI generates platform-specific descriptions (YouTube, Spotify, Apple, LinkedIn, TikTok, Twitter)
- [ ] **AI-11**: AI generates platform-specific hashtags
- [ ] **AI-12**: AI extracts episode summary and topics

### Research

- [ ] **RSRCH-01**: Pipeline queries YouTube Data API for top education podcast videos
- [ ] **RSRCH-02**: Pipeline analyzes title patterns in top-performing content
- [ ] **RSRCH-03**: Pipeline analyzes thumbnail patterns in top-performing content
- [ ] **RSRCH-04**: Pipeline surfaces research insights in review UI
- [ ] **RSRCH-05**: Research informs AI suggestions for titles and thumbnails

### Platform Exports

- [ ] **EXPORT-01**: Pipeline exports YouTube video (MP4, H.264, -14 LUFS, faststart)
- [ ] **EXPORT-02**: Pipeline exports YouTube thumbnail (1280x720)
- [ ] **EXPORT-03**: Pipeline exports Spotify audio (MP3 320kbps, -16 LUFS, ID3 tags)
- [ ] **EXPORT-04**: Pipeline exports Apple Podcasts audio (M4A AAC, -16 LUFS, chapters)
- [ ] **EXPORT-05**: Pipeline exports TikTok vertical clips (9:16, under 60s, -14 LUFS)
- [ ] **EXPORT-06**: Pipeline exports Instagram Reels vertical clips (9:16)
- [ ] **EXPORT-07**: Pipeline exports YouTube Shorts vertical clips (9:16)
- [ ] **EXPORT-08**: Pipeline exports LinkedIn clips (1:1 square, under 10 min)
- [ ] **EXPORT-09**: Pipeline exports Twitter/X clips (16:9, under 2:20)
- [ ] **EXPORT-10**: Pipeline exports Facebook clips
- [ ] **EXPORT-11**: User can select which platforms to export for each job
- [ ] **EXPORT-12**: Pipeline generates marketing copy document with all platform text

### Review UI

- [ ] **UI-01**: Web UI displays video preview with timeline
- [ ] **UI-02**: Web UI shows visual markers for proposed cuts
- [ ] **UI-03**: Web UI allows reviewing and approving filler cuts
- [ ] **UI-04**: Web UI allows reviewing and approving content cuts
- [ ] **UI-05**: Web UI allows previewing clips before/after cuts
- [ ] **UI-06**: Web UI displays viral clip candidates for selection
- [ ] **UI-07**: User can select which clips to export
- [ ] **UI-08**: User can choose crop ratio per clip (16:9, 9:16, 1:1)
- [ ] **UI-09**: Web UI displays thumbnail candidates in grid
- [ ] **UI-10**: User can select thumbnails (multiple for A/B testing)
- [ ] **UI-11**: User can edit thumbnail text overlay suggestions
- [ ] **UI-12**: Web UI has tabs for each platform's marketing copy
- [ ] **UI-13**: User can edit marketing copy with character count warnings
- [ ] **UI-14**: Web UI shows research insights as hints
- [ ] **UI-15**: Web UI has export settings panel (platforms, quality)
- [ ] **UI-16**: Web UI shows render progress
- [ ] **UI-17**: Web UI persists state (can close and resume)
- [ ] **UI-18**: Web UI works on mobile (responsive design)

### CLI & Workflow

- [ ] **CLI-01**: CLI command to create new job from video file
- [ ] **CLI-02**: CLI command to run pipeline stages
- [ ] **CLI-03**: CLI command to check job status
- [ ] **CLI-04**: CLI command to launch review UI
- [ ] **CLI-05**: Pipeline is resumable from any stage
- [ ] **CLI-06**: Pipeline writes state after each stage completion
- [ ] **CLI-07**: User can toggle features on/off per job (captions, graphics, cuts)
- [ ] **CLI-08**: Pipeline has configurable retry logic for API failures
- [ ] **CLI-09**: Pipeline logs all operations (structured JSON logging)

## v2 Requirements

Deferred to future release. Tracked but not in current roadmap.

### Thumbnails
- **THUMB-01**: AI generates full thumbnails from scratch (not just frame extraction)
- **THUMB-02**: AI creates text overlays with proper design (not just suggestions)

### B-Roll
- **BROLL-01**: Pipeline integrates stock video API
- **BROLL-02**: AI identifies where to insert B-roll
- **BROLL-03**: Pipeline automatically inserts B-roll at marked positions

### Upload
- **UPLOAD-01**: Pipeline uploads directly to YouTube via API
- **UPLOAD-02**: Pipeline uploads to Spotify via RSS feed update
- **UPLOAD-03**: Pipeline uploads to TikTok via API
- **UPLOAD-04**: Pipeline schedules uploads for optimal times

### Advanced
- **ADV-01**: Multi-camera support (switching between angles)
- **ADV-02**: Speaker diarization (who said what)
- **ADV-03**: Analytics integration (track performance)

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
|---------|--------|
| Live recording | Use Riverside/Zoom for recording, we do post-production |
| Real-time editing preview | Computationally expensive, unnecessary for workflow |
| Collaborative editing | Single-user tool for now, adds complexity |
| Social media scheduling | Use Buffer/Later, don't reinvent |
| AI voice cloning | Ethical concerns, not needed |
| Music/sound effects library | Use separate tools, licensing complexity |
| Video effects/transitions | Keep it simple, focus on cleanup not creative editing |

## Traceability

Which phases cover which requirements. Updated during roadmap creation.

| Requirement | Phase | Status |
|-------------|-------|--------|
| AUDIO-01 | Phase 2: Ingest and Transcribe | Pending |
| AUDIO-02 | Phase 2: Ingest and Transcribe | Pending |
| AUDIO-03 | Phase 2: Ingest and Transcribe | Pending |
| AUDIO-04 | Phase 2: Ingest and Transcribe | Pending |
| AUDIO-05 | Phase 2: Ingest and Transcribe | Pending |
| AUDIO-06 | Phase 2: Ingest and Transcribe | Pending |
| AUDIO-07 | Phase 2: Ingest and Transcribe | Pending |
| AUDIO-08 | Phase 2: Ingest and Transcribe | Pending |
| AUDIO-09 | Phase 2: Ingest and Transcribe | Pending |
| TRANS-01 | Phase 2: Ingest and Transcribe | Pending |
| TRANS-02 | Phase 2: Ingest and Transcribe | Pending |
| TRANS-03 | Phase 2: Ingest and Transcribe | Pending |
| TRANS-04 | Phase 2: Ingest and Transcribe | Pending |
| TRANS-05 | Phase 2: Ingest and Transcribe | Pending |
| VIDEO-01 | Phase 2: Ingest and Transcribe | Pending |
| VIDEO-02 | Phase 2: Ingest and Transcribe | Pending |
| VIDEO-03 | Phase 2: Ingest and Transcribe | Pending |
| VIDEO-04 | Phase 2: Ingest and Transcribe | Pending |
| VIDEO-05 | Phase 2: Ingest and Transcribe | Pending |
| VIDEO-06 | Phase 3: AI Analysis | Pending |
| VIDEO-07 | Phase 3: AI Analysis | Pending |
| GRAPH-01 | Phase 6: Render and Export | Pending |
| GRAPH-02 | Phase 6: Render and Export | Pending |
| GRAPH-03 | Phase 6: Render and Export | Pending |
| GRAPH-04 | Phase 6: Render and Export | Pending |
| GRAPH-05 | Phase 6: Render and Export | Pending |
| GRAPH-06 | Phase 6: Render and Export | Pending |
| AI-01 | Phase 3: AI Analysis | Pending |
| AI-02 | Phase 3: AI Analysis | Pending |
| AI-03 | Phase 3: AI Analysis | Pending |
| AI-04 | Phase 3: AI Analysis | Pending |
| AI-05 | Phase 3: AI Analysis | Pending |
| AI-06 | Phase 3: AI Analysis | Pending |
| AI-07 | Phase 3: AI Analysis | Pending |
| AI-08 | Phase 3: AI Analysis | Pending |
| AI-09 | Phase 3: AI Analysis | Pending |
| AI-10 | Phase 3: AI Analysis | Pending |
| AI-11 | Phase 3: AI Analysis | Pending |
| AI-12 | Phase 3: AI Analysis | Pending |
| RSRCH-01 | Phase 4: Research Integration | Pending |
| RSRCH-02 | Phase 4: Research Integration | Pending |
| RSRCH-03 | Phase 4: Research Integration | Pending |
| RSRCH-04 | Phase 4: Research Integration | Pending |
| RSRCH-05 | Phase 4: Research Integration | Pending |
| EXPORT-01 | Phase 6: Render and Export | Pending |
| EXPORT-02 | Phase 6: Render and Export | Pending |
| EXPORT-03 | Phase 6: Render and Export | Pending |
| EXPORT-04 | Phase 6: Render and Export | Pending |
| EXPORT-05 | Phase 6: Render and Export | Pending |
| EXPORT-06 | Phase 6: Render and Export | Pending |
| EXPORT-07 | Phase 6: Render and Export | Pending |
| EXPORT-08 | Phase 6: Render and Export | Pending |
| EXPORT-09 | Phase 6: Render and Export | Pending |
| EXPORT-10 | Phase 6: Render and Export | Pending |
| EXPORT-11 | Phase 6: Render and Export | Pending |
| EXPORT-12 | Phase 6: Render and Export | Pending |
| UI-01 | Phase 5: Review Dashboard | Pending |
| UI-02 | Phase 5: Review Dashboard | Pending |
| UI-03 | Phase 5: Review Dashboard | Pending |
| UI-04 | Phase 5: Review Dashboard | Pending |
| UI-05 | Phase 5: Review Dashboard | Pending |
| UI-06 | Phase 5: Review Dashboard | Pending |
| UI-07 | Phase 5: Review Dashboard | Pending |
| UI-08 | Phase 5: Review Dashboard | Pending |
| UI-09 | Phase 5: Review Dashboard | Pending |
| UI-10 | Phase 5: Review Dashboard | Pending |
| UI-11 | Phase 5: Review Dashboard | Pending |
| UI-12 | Phase 5: Review Dashboard | Pending |
| UI-13 | Phase 5: Review Dashboard | Pending |
| UI-14 | Phase 5: Review Dashboard | Pending |
| UI-15 | Phase 5: Review Dashboard | Pending |
| UI-16 | Phase 5: Review Dashboard | Pending |
| UI-17 | Phase 5: Review Dashboard | Pending |
| UI-18 | Phase 5: Review Dashboard | Pending |
| CLI-01 | Phase 1: Foundation and CLI | Pending |
| CLI-02 | Phase 1: Foundation and CLI | Pending |
| CLI-03 | Phase 1: Foundation and CLI | Pending |
| CLI-04 | Phase 1: Foundation and CLI | Pending |
| CLI-05 | Phase 1: Foundation and CLI | Pending |
| CLI-06 | Phase 1: Foundation and CLI | Pending |
| CLI-07 | Phase 1: Foundation and CLI | Pending |
| CLI-08 | Phase 1: Foundation and CLI | Pending |
| CLI-09 | Phase 1: Foundation and CLI | Pending |

**Coverage:**
- v1 requirements: 64 total
- Mapped to phases: 64
- Unmapped: 0

---
*Requirements defined: 2026-01-29*
*Last updated: 2026-01-29 (roadmap traceability added)*
