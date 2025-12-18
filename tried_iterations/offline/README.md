# Free Fire VLM Analyzer

Analyzes Free Fire gameplay videos using AI.

## Quick Start
1. Put videos in `data/videos_raw/`
2. Run: `python scripts/validate_setup.py`
3. Run: `python scripts/extract_frames.py --fps 1`
4. Run: `python scripts/analyze_video.py --video-id <VIDEO_NAME> --test`

## Requirements
- Python 3.8+
- GPU recommended (CPU works but slow)
- ~4GB free disk space for AI model

## How It Works
1. **Extract Frames**: Converts video to images (1 per second)
2. **Analyze Frames**: AI looks at each image and describes what's happening
3. **Aggregate Results**: Combines all frame analyses into one report

## Output
Results saved to: `data/outputs/video_analyses/<video_name>_analysis.json`

Contains:
- Total kills and deaths
- Player skill level
- Weapons used
- Major events with timestamps
- Frame-by-frame analysis