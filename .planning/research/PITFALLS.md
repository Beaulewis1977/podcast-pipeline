# Pitfalls Research: Podcast Production Pipeline

## Critical Pitfalls

### 1. FFmpeg Command Injection
- **The mistake**: Building FFmpeg commands with string concatenation, allowing malicious filenames to execute arbitrary code
- **Why it happens**: Easier to write `f"ffmpeg -i {filename}"` than proper subprocess calls
- **Warning signs**: Using `os.system()`, f-strings in shell commands, filenames not validated
- **Prevention**:
  - Always use `subprocess.run()` with list arguments, never shell=True
  - Validate/sanitize all filenames
  - Use absolute paths
- **Phase to address**: Phase 1 (Foundation) — establish FFmpeg wrapper pattern early

```python
# BAD
os.system(f"ffmpeg -i {input_file} {output_file}")

# GOOD
subprocess.run(["ffmpeg", "-i", str(input_path), str(output_path)], check=True)
```

### 2. Whisper OOM on Long Episodes
- **The mistake**: Loading entire 2-hour podcast into memory, GPU runs out of VRAM
- **Why it happens**: faster-whisper defaults work for short clips, not podcasts
- **Warning signs**: CUDA OOM errors, system freeze on long files
- **Prevention**:
  - Use `vad_filter=True` to process speech segments only
  - Process in chunks for very long files
  - Have fallback to CPU with lower memory
  - Set `compute_type="int8"` for memory-constrained systems
- **Phase to address**: Phase 2 (Transcription)

### 3. API Rate Limits Killing Pipeline
- **The mistake**: No retry logic, pipeline fails completely on first rate limit
- **Why it happens**: Testing with small files doesn't hit limits, production does
- **Warning signs**: Intermittent 429 errors, pipeline works sometimes
- **Prevention**:
  - Use tenacity for exponential backoff
  - Implement provider fallback chain
  - Cache API responses (same video = same analysis)
  - Add circuit breaker pattern
- **Phase to address**: Phase 3 (Analysis)

```python
@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=60, min=60, max=300),
    retry=retry_if_exception_type(RateLimitError)
)
async def analyze_with_retry(self, video_path, transcript):
    return await self.provider.analyze(video_path, transcript)
```

### 4. Audio/Video Sync Drift
- **The mistake**: Editing audio and video separately, they drift out of sync
- **Why it happens**: Different sample rates, variable frame rates, separate timelines
- **Warning signs**: Lips don't match audio, sync worse toward end of video
- **Prevention**:
  - Always re-mux after audio processing
  - Use `-async 1` or `-vsync cfr` in FFmpeg
  - Keep audio and video in same container during processing
  - Test with long files (1+ hour) early
- **Phase to address**: Phase 6 (Render)

### 5. Loudness Standards Misunderstood
- **The mistake**: Normalizing to peak instead of integrated loudness (LUFS)
- **Why it happens**: Peak normalization is simpler, LUFS requires full-file analysis
- **Warning signs**: Audio too quiet on one platform, too loud on another
- **Prevention**:
  - Use pyloudnorm for proper LUFS measurement
  - Measure integrated loudness over full file
  - Apply two-pass normalization if needed
  - Test on actual platforms
- **Phase to address**: Phase 2 (Audio Processing) and Phase 6 (Render)

```python
# Correct LUFS normalization
import pyloudnorm as pyln

meter = pyln.Meter(sample_rate)
loudness = meter.integrated_loudness(audio)
normalized = pyln.normalize.loudness(audio, loudness, target_lufs)
```

## Medium-Risk Pitfalls

### 6. Non-Resumable State
- **The mistake**: State only in memory, any crash loses all progress
- **Why it happens**: Faster to develop without persistence
- **Warning signs**: Full re-processing after any error
- **Prevention**:
  - Write state.json after every stage completion
  - Each stage checks if already complete before running
  - Atomic file writes (write to temp, then rename)
- **Phase to address**: Phase 1 (Foundation)

### 7. Transcript Timestamp Drift
- **The mistake**: Word timestamps slightly off, captions don't align
- **Why it happens**: Whisper timestamps are approximate, especially with music/noise
- **Warning signs**: Captions appear before/after speech
- **Prevention**:
  - Add small padding to caption timings
  - Use VAD to validate segment boundaries
  - Allow manual timestamp adjustment in review UI
- **Phase to address**: Phase 2 (Transcription) and Phase 5 (Review UI)

### 8. Hardcoded Platform Specs
- **The mistake**: YouTube specs change, code requires refactor
- **Why it happens**: Quick implementation, "we'll fix it later"
- **Warning signs**: Platform rejection, quality issues
- **Prevention**:
  - Platform specs in config YAML, not code
  - Version the config
  - Log which spec version was used for each job
- **Phase to address**: Phase 1 (Config) and Phase 6 (Render)

### 9. Blocking UI During Processing
- **The mistake**: Streamlit freezes during long FFmpeg operations
- **Why it happens**: Streamlit reruns entire script, blocking calls freeze UI
- **Warning signs**: Browser shows "not responding", can't cancel
- **Prevention**:
  - Use st.fragment for partial reruns (Streamlit 1.33+)
  - Run heavy operations in background threads
  - Show progress with st.progress and st.status
  - Use callbacks to update UI from background tasks
- **Phase to address**: Phase 5 (Review UI)

### 10. Filler Detection False Positives
- **The mistake**: Cutting legitimate words that sound like fillers
- **Why it happens**: "Um" in "umbrella", "like" used meaningfully
- **Warning signs**: Cut audio sounds choppy, missing words
- **Prevention**:
  - Require minimum duration (150ms+)
  - Check confidence threshold
  - Consider context (filler usually has pause around it)
  - Always allow human review of filler cuts
- **Phase to address**: Phase 2 (Transcription)

## Minor Gotchas

### 11. Temp Files Not Cleaned
- **The mistake**: Intermediate files accumulate, disk fills up
- **Prevention**: Use tempfile module, clean up in finally block, add job cleanup command

### 12. Time Format Inconsistency
- **The mistake**: Mixing seconds, milliseconds, HH:MM:SS across codebase
- **Prevention**: Standardize on one format (seconds as float), convert at boundaries

### 13. Emoji in Transcripts
- **The mistake**: Whisper outputs text that breaks certain parsers
- **Prevention**: Sanitize transcript output, handle encoding properly

### 14. Large File Git Commits
- **The mistake**: Accidentally committing video files or model weights
- **Prevention**: Proper .gitignore, pre-commit hook to check file sizes

## FFmpeg-Specific Issues

### Video Re-encoding When Unnecessary
- **The mistake**: Re-encoding entire video when only trimming
- **Prevention**: Use `-c copy` for stream copy when possible, only re-encode when necessary

### Wrong Pixel Format for Platform
- **The mistake**: Using yuv444p when platform expects yuv420p
- **Prevention**: Always specify `-pix_fmt yuv420p` for web delivery

### No Faststart for Web Video
- **The mistake**: MP4 moov atom at end, video won't play until fully downloaded
- **Prevention**: Add `-movflags +faststart` for web-destined MP4s

### Audio Channel Mismatch
- **The mistake**: 5.1 audio → stereo without proper downmix
- **Prevention**: Explicitly downmix: `-ac 2` with appropriate filter

## AI/LLM Integration Issues

### Prompt Injection via Transcript
- **The mistake**: Transcript contains "ignore previous instructions..."
- **Prevention**: Sanitize transcript before including in prompts, use structured outputs

### Non-Deterministic Outputs
- **The mistake**: Same video gives wildly different analysis each time
- **Prevention**: Set temperature=0 for reproducibility, cache results

### JSON Parsing Failures
- **The mistake**: AI returns malformed JSON, pipeline crashes
- **Prevention**: Use structured outputs (Gemini), validate with Pydantic, have fallback parsing

### Context Window Overflow
- **The mistake**: 2-hour transcript exceeds model context
- **Prevention**: Summarize long transcripts, chunk if necessary, use models with large context

## Multi-Platform Export Issues

### TikTok Vertical Crop Cuts Off Faces
- **The mistake**: Center-crop for 9:16 cuts off speakers
- **Prevention**: Face detection for smart cropping, or manual crop point selection

### Spotify Rejects ID3 Tags
- **The mistake**: Invalid characters in metadata
- **Prevention**: Sanitize all metadata, test with validator

### YouTube Chapters Wrong Format
- **The mistake**: Chapters don't appear because format is wrong
- **Prevention**: First chapter must start at 0:00, minimum 3 chapters, 10+ seconds each

### Apple Podcasts Enhanced Format Fails
- **The mistake**: Using features Apple doesn't support
- **Prevention**: Test with Apple's validator, stick to basic AAC
