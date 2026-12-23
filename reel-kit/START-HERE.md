# Ascelstack gameplay reels

This kit is installed at C:\reelblender\reel-kit on your Windows laptop. Keep the existing ReelForge environments, Kokoro model files, Ascelstack Reels brand assets and Blender 5.3 installed.

**ChatGPT** — In a new chat, attach or paste ChatGPT/Ascelstack-Gameplay.md once. Say “Make the next reel about [topic].” Copy the whole brief using the code block’s Copy button and double-click render.cmd. If you already have a saved brief, drag its .txt file onto render.cmd. A saved brief works with no model connection.

**Antigravity CLI** — Start agy in C:\reelblender and enter “/ascelstack-gameplay make one reel about [topic]”. The project skill is already installed in .agents/skills/ascelstack-gameplay/SKILL.md. Restart an existing CLI session if it predates installation. The CLI runs the local launcher.

**Results** — Look for the unique Ascelstack folder printed by the launcher in Downloads. It contains the MP4, cover, Instagram caption with footage credit, contact sheet and three crop previews. The editable Blender project stays in ReelForge/episodes. The renderer keeps the previous 1080 × 1920 composition, logo position, Layered A wipe, word captions, music and local Kokoro voice. Artwork uses a shared icon set. Use the contact sheet for an editorial check.

**Usage** — Each model supplies only the short text brief. Rendering uses your hardware without AI API calls. Cached Roblox windows can be used offline. When all cached windows are used, the runner fetches another excerpt from the credited sources and records which part it used. The bundled source pool is finite. Keep the cache and its .used folders together. The kit depends on this laptop’s existing environments and is not a standalone Blender or voice-model installer.

To restore the kit on this configured laptop, extract reel-kit into C:\reelblender and copy Antigravity/ascelstack-gameplay into the project’s .agents/skills folder if needed. Keep any newer .used folders when restoring. To try without any model, drag example.txt onto render.cmd.

---
Made by Arnab Basak
