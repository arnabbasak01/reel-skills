# Ascelstack Reel Skills

Create short branded tech reels with a compact ChatGPT brief or an Antigravity CLI skill. The local renderer handles narration, graphics, gameplay, timing and export.

## Requirements

Windows, Python 3.12, Blender 5.3, internet for initial setup and new gameplay. The renderer uses Windows fonts. Install Blender separately.

## Setup

From the repository root run:

~~~powershell
powershell -ExecutionPolicy Bypass -File reel-kit/setup.ps1
~~~

The setup creates a local environment and downloads Kokoro voice models. It does not require a paid voice API. Set ASCEL_BLENDER to your Blender executable if installed elsewhere.

For FFmpeg binaries, locate the static-ffmpeg package's bin directory after installation or set ASCEL_FFMPEG and ASCEL_FFPROBE to your installed executables. Set ASCEL_YTDLP to yt-dlp.exe if needed. ASCEL_WORK and ASCEL_EXPORT override the render workspace and Downloads output directory.

## ChatGPT

Paste reel-kit/ChatGPT/Ascelstack-Gameplay.md into a chat and request a topic. Copy the returned brief and run reel-kit/render.cmd. Desktop ChatGPT chat needs a local launcher for rendering.

## Antigravity CLI

Open this repository in Antigravity and invoke /ascelstack-gameplay with a topic. The project skill lives in .agents/skills/ascelstack-gameplay. The CLI must have local shell access.

The default Kokoro Heart voice uses 0.88 speed and a 0.6-second pause between beats. Each spoken phrase stays on a dark caption panel for its beat, with quieter music and cues. Downloaded gameplay uses a source at least 1080 pixels on each axis. When supplying a clip, check its native resolution before rendering.

For reference-inspired non-meme reels, both skill entry points now support a storytelling mode: a 20–29 second hook/setup/reveal/fix/callback arc, natural 45–65 word narration, phrase-level captions, original animated Blender/vector cards when requested, and motion-led transitions. References provide pacing and visual grammar only; do not reuse their footage, voice, music or wording. Keep the official mark and Layered A inside portrait, 4:5 and square safe areas.

## Local example

~~~powershell
reel-kit/render.cmd reel-kit/example.txt
~~~

Outputs go to a unique Ascelstack folder in Downloads. Each includes an MP4, cover, Instagram caption, contact sheet and crop preview. The editable Blender project is in renders.

The default footage sources are credited in the output. Check the source terms before commercial use. Gameplay is downloaded on demand and tracked in the local cache. To supply cleared footage, set ASCEL_GAME_CLIP to its absolute path and ASCEL_GAME_CREDIT to its attribution. Footage must be at least as long as the narration. ASCEL_VOICE selects a Kokoro voice such as af_bella.

The logo and captions sit within centered portrait, 4:5 and square crops. Repost overlays can still cover them. Review crop previews before publishing.

No API keys, generated videos, model weights or third-party gameplay are committed.

---
Made by Arnab Basak
