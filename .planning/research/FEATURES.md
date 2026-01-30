# Features Research: Podcast Production Pipeline

## Competitor Landscape

| Tool | Strengths | Weaknesses | Price |
|------|-----------|------------|-------|
| **Descript** | Best transcription editing, "edit audio like text" | Expensive, closed ecosystem | $12-24/mo |
| **Riverside** | High quality recording, built-in transcription | Limited post-production | $15-24/mo |
| **Opus Clip** | AI viral clip detection, good for shorts | Only clips, no full editing | $15-40/mo |
| **Podcastle** | All-in-one, good noise reduction | Jack of all trades | $12-24/mo |
| **Auphonic** | Best audio leveling, loudness normalization | Audio only, no video | $11-99/mo |
| **Kapwing** | Browser-based, good for captions | Generic, not podcast-focused | $16-50/mo |

## Table Stakes
Features users expect. Missing these = tool is incomplete.

### Audio Processing
- **Loudness normalization**: Match platform specs (-14 LUFS YouTube, -16 LUFS Spotify)
  - Complexity: Low
  - Dependencies: None
- **Noise reduction**: Remove background hum, AC noise
  - Complexity: Medium (needs good defaults)
  - Dependencies: Audio extraction
- **Filler word removal**: Auto-detect and cut "um", "uh", "like"
  - Complexity: Medium
  - Dependencies: Transcription with word timestamps

### Transcription
- **Full transcript**: Complete text of episode
  - Complexity: Low
  - Dependencies: Audio extraction
- **Word-level timestamps**: Each word timed for captions/editing
  - Complexity: Low (Whisper provides this)
  - Dependencies: Transcription
- **Export formats**: TXT, SRT, VTT
  - Complexity: Low
  - Dependencies: Transcript

### Video Processing
- **Basic color correction**: Auto white balance, exposure
  - Complexity: Medium
  - Dependencies: None
- **Dead air removal**: Cut extended silences
  - Complexity: Medium
  - Dependencies: Audio analysis

### Multi-Platform Export
- **YouTube export**: Proper codec, resolution, loudness
  - Complexity: Low
  - Dependencies: Render pipeline
- **Podcast audio**: MP3/M4A with proper metadata
  - Complexity: Low
  - Dependencies: Audio processing
- **Vertical clips**: 9:16 for TikTok/Reels/Shorts
  - Complexity: Medium (cropping decisions)
  - Dependencies: Clip detection

## Differentiators
Features that set apart from competitors.

### AI-Powered Analysis
- **Content cut suggestions**: AI identifies boring/tangent sections
  - Complexity: High
  - Why differentiating: Most tools don't do content-aware cuts, just silence
  - Dependencies: Transcript + video analysis
- **Viral moment detection**: Find clip-worthy segments
  - Complexity: High
  - Why differentiating: Opus Clip does this, few others
  - Dependencies: Transcript + engagement signals
- **Research-informed suggestions**: Analyze what works in niche
  - Complexity: High
  - Why differentiating: Unique — no tool does this
  - Dependencies: YouTube/Spotify API, trend analysis

### Marketing Generation
- **Platform-specific copy**: Different tone for LinkedIn vs TikTok
  - Complexity: Medium
  - Why differentiating: Most generate generic descriptions
  - Dependencies: Transcript, research
- **Title A/B options**: Multiple title variants to test
  - Complexity: Low
  - Why differentiating: Forces thinking about titles
  - Dependencies: Content analysis
- **Hashtag research**: Current trending tags in niche
  - Complexity: Medium
  - Why differentiating: Usually manual research
  - Dependencies: Platform APIs

### Workflow
- **Human-in-the-loop review**: AI suggests, human approves
  - Complexity: Medium
  - Why differentiating: Full control without full manual work
  - Dependencies: Review UI
- **Resumable pipeline**: Stop and continue from any stage
  - Complexity: Medium
  - Why differentiating: Most tools require full re-processing
  - Dependencies: State management
- **Multi-track audio support**: Separate tracks per speaker
  - Complexity: High
  - Why differentiating: Individual control per host
  - Dependencies: Track detection, sync

### Graphics
- **Burned-in captions**: Styled captions in video
  - Complexity: Medium
  - Why differentiating: Table stakes for shorts, not all tools include
  - Dependencies: Transcript
- **Lower thirds**: Speaker name graphics
  - Complexity: Medium
  - Why differentiating: Professional look without editor
  - Dependencies: Speaker detection or manual config
- **Episode title card**: Intro/outro graphics
  - Complexity: Low
  - Why differentiating: Template-based, easy wins
  - Dependencies: None

## Anti-Features
Things to deliberately NOT build.

- **Real-time recording**: Use Riverside/Zoom for recording. We do post-production.
- **Live editing preview**: Computationally expensive, unnecessary for workflow
- **Collaborative editing**: Single user tool for now, adds complexity
- **Social media scheduling**: Use Buffer/Later, don't reinvent
- **Direct platform upload v1**: Get files right first, upload manually initially
- **AI voice cloning**: Ethical concerns, not needed
- **Music/sound effects library**: Use separate tools, licensing complexity

## Feature Dependencies

```
Audio Extraction ─┬─► Transcription ─┬─► Filler Detection
                  │                  ├─► Content Analysis ─► Cut Suggestions
                  │                  ├─► Captions
                  │                  └─► Marketing Copy
                  │
                  └─► Loudness Analysis ─► Normalization

Video Input ─┬─► Proxy Creation ─► AI Analysis ─┬─► Viral Clips
             │                                   ├─► Thumbnails
             │                                   └─► Content Cuts
             │
             └─► Color Analysis ─► Correction

Research (parallel) ─► Informs Analysis & Marketing

All Analysis ─► Review UI ─► Render ─► Platform Exports
```

## Priority Ranking

1. **Must have for v1:**
   - Transcription + filler removal
   - Audio normalization
   - Multi-platform export (YouTube, Spotify, Apple)
   - Basic captions
   - Web review UI

2. **Should have for v1:**
   - Content cut suggestions
   - Viral clip detection
   - Thumbnail extraction
   - Marketing copy generation
   - Vertical clip export

3. **Nice to have for v1:**
   - Research-informed suggestions
   - Lower thirds graphics
   - Multi-track audio support

4. **Defer to v2:**
   - Full AI thumbnail generation
   - B-roll insertion
   - Auto-upload
   - Advanced graphics (animations)
