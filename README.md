<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v2/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/v2/hero-light.svg">
  <img src="assets/v2/hero-dark.svg" width="100%" alt="Hariharan. Software that runs on your device, not on someone else’s server. A coder and a cat sit on a roof above a city while a train carries the logos of the tools in use.">
</picture>

I build private, fast apps for people who would rather not hand their data to a server:<br>
Kotlin and React on the surface, Rust, Go and TypeScript underneath. Based in Chennai, India.

<a href="mailto:hhari64099@gmail.com"><img src="assets/v2/buttons/email.svg" height="36" alt="Email hhari64099@gmail.com"></a>
<a href="https://www.linkedin.com/in/hariharan-developer143"><img src="assets/v2/buttons/linkedin.svg" height="36" alt="LinkedIn"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v2/story-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/v2/story-light.svg">
  <img src="assets/v2/story-dark.svg" width="100%" alt="The server has the day off: it sleeps in a hammock while a phone and a laptop send files straight to each other.">
</picture>

</div>

## Building now

- 🦅 **[Stark Browser](https://github.com/Dev-hari1433/Stark-Browser)**: preview 0.8.0 is out with tab groups and a floating video window. Next is the first properly signed release.
- 🎬 **[Torrent Streamer](https://github.com/Dev-hari1433/torrent-streamer-mobile)**: the gesture player and full-speed mobile data are in. Next is the first public APK.
- 📡 **[Starlink](https://github.com/Dev-hari1433/Starlink)**: making direct browser-to-browser transfers faster over long distances.

## Selected work

<a href="https://github.com/Dev-hari1433/Stark-Browser"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/v2/demos/still/stark-browser.webp"><img src="assets/v2/demos/stark-browser.webp" width="440" align="right" alt="Animated demo of Stark Browser: shields switch on, eleven filter lists, locked private tabs"></picture></a>

### Stark Browser

An Android browser that blocks ads and trackers without phoning home. GeckoView draws the pages and a Rust core decides what may load.

**Every request is checked within 50&nbsp;ms**, or the page goes on without the blocker. Covered by over 500 Rust and Kotlin tests.

<a href="https://github.com/Dev-hari1433/Stark-Browser/tree/main/crates"><img src="assets/v2/badges/rust.svg" height="26" alt="Rust"></a> <a href="https://github.com/Dev-hari1433/Stark-Browser/tree/main/android"><img src="assets/v2/badges/kotlin.svg" height="26" alt="Kotlin"></a> <a href="https://github.com/Dev-hari1433/Stark-Browser/tree/main/android"><img src="assets/v2/badges/compose.svg" height="26" alt="Jetpack Compose"></a> <a href="https://github.com/Dev-hari1433/Stark-Browser/tree/main/crates/browser-storage"><img src="assets/v2/badges/sqlite.svg" height="26" alt="SQLite"></a> <a href="https://github.com/Dev-hari1433/Stark-Browser/blob/main/crates/browser-net/Cargo.toml"><img src="assets/v2/badges/tokio.svg" height="26" alt="Tokio"></a>

<a href="https://github.com/Dev-hari1433/Stark-Browser/releases"><img src="assets/v2/buttons/download.svg" height="36" alt="Download preview"></a> <a href="https://github.com/Dev-hari1433/Stark-Browser"><img src="assets/v2/buttons/source.svg" height="36" alt="Source code"></a>

<br clear="all">

<a href="https://github.com/Dev-hari1433/torrent-streamer-mobile"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/v2/demos/still/torrent-streamer.webp"><img src="assets/v2/demos/torrent-streamer.webp" width="440" align="right" alt="Animated demo of Torrent Streamer: a video is chosen, then plays while its pieces arrive"></picture></a>

### Torrent Streamer

Plays a film on Android while it is still downloading. The torrent engine runs on the phone, and the cache is emptied when you stop.

**16.8 to 145.9&nbsp;MB/s from one peer** after patching the torrent library (simulated line, 50&nbsp;ms round trip). An 80&nbsp;GB film needs at most 350&nbsp;MB.

<a href="https://github.com/Dev-hari1433/torrent-streamer-mobile/tree/main/go-engine"><img src="assets/v2/badges/go.svg" height="26" alt="Go"></a> <a href="https://github.com/Dev-hari1433/Stark-Browser/tree/main/android"><img src="assets/v2/badges/kotlin.svg" height="26" alt="Kotlin"></a> <a href="https://github.com/Dev-hari1433/torrent-streamer-mobile/tree/main/android-app"><img src="assets/v2/badges/android.svg" height="26" alt="Android"></a> <a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/server/src/transcoding/Transcoder.ts"><img src="assets/v2/badges/ffmpeg.svg" height="26" alt="FFmpeg"></a>

<a href="https://github.com/Dev-hari1433/torrent-streamer-mobile#how-it-works"><img src="assets/v2/buttons/how.svg" height="36" alt="How it works"></a> <a href="https://github.com/Dev-hari1433/torrent-streamer-mobile"><img src="assets/v2/buttons/source.svg" height="36" alt="Source code"></a>

<br clear="all">

<a href="https://starlink.tonystark1.workers.dev"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/v2/demos/still/starlink.webp"><img src="assets/v2/demos/starlink.webp" width="440" align="right" alt="Animated demo of Starlink: files fly from a laptop browser to a phone browser"></picture></a>

### Starlink

Sends files, folders and clipboard straight from one browser to another. No account and no upload, so the server never sees the files.

**Over 500&nbsp;Mbps** on the local network route, measured with both browsers on one 4-core machine. Every 4&nbsp;MB block is verified with SHA-256.

<a href="https://github.com/Dev-hari1433/Starlink/tree/main/client/src"><img src="assets/v2/badges/typescript.svg" height="26" alt="TypeScript"></a> <a href="https://github.com/Dev-hari1433/Starlink/blob/main/client/src/App.tsx"><img src="assets/v2/badges/react.svg" height="26" alt="React"></a> <a href="https://github.com/Dev-hari1433/Starlink/tree/main/client/src"><img src="assets/v2/badges/webrtc.svg" height="26" alt="WebRTC"></a> <a href="https://github.com/Dev-hari1433/Starlink/tree/main/cloudflare"><img src="assets/v2/badges/workers.svg" height="26" alt="Cloudflare Workers"></a>

<a href="https://starlink.tonystark1.workers.dev"><img src="assets/v2/buttons/live.svg" height="36" alt="Live demo"></a> <a href="https://github.com/Dev-hari1433/Starlink"><img src="assets/v2/buttons/source.svg" height="36" alt="Source code"></a>

<br clear="all">

<a href="https://github.com/Dev-hari1433/Online-torrent-streamer"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/v2/demos/still/lumora.webp"><img src="assets/v2/demos/lumora.webp" width="440" align="right" alt="Animated demo of Lumora: pieces of the open film Sintel arrive and playback starts in the browser"></picture></a>

### Lumora

The self-hosted web version of the same idea: paste a magnet link and the film starts in the browser, MKV included.

**Runs within 512&nbsp;MB of RAM**, because video is repackaged into HLS and never re-encoded.

<a href="https://github.com/Dev-hari1433/Tinywow/tree/main/app"><img src="assets/v2/badges/nextjs.svg" height="26" alt="Next.js"></a> <a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/server/src/index.ts"><img src="assets/v2/badges/express.svg" height="26" alt="Express"></a> <a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/server/src/transcoding/Transcoder.ts"><img src="assets/v2/badges/ffmpeg.svg" height="26" alt="FFmpeg"></a> <a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/server/src/infra/RedisStore.ts"><img src="assets/v2/badges/redis.svg" height="26" alt="Redis"></a> <a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/Dockerfile"><img src="assets/v2/badges/docker.svg" height="26" alt="Docker"></a>

<a href="https://github.com/Dev-hari1433/Online-torrent-streamer#quick-start"><img src="assets/v2/buttons/run.svg" height="36" alt="Run with Docker"></a> <a href="https://github.com/Dev-hari1433/Online-torrent-streamer"><img src="assets/v2/buttons/source.svg" height="36" alt="Source code"></a>

<br clear="all">

<a href="https://tinyclone-lake.vercel.app"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/v2/demos/still/tinyclone.webp"><img src="assets/v2/demos/tinyclone.webp" width="440" align="right" alt="Animated demo of TinyClone: a search for video tools, then the tool directory scrolling past"></picture></a>

### TinyClone

One place for everyday file jobs: PDF, image, video and writing tools, with no account.

**210 of its 253 tools work today.** The other 43 are marked as planned and say what is missing.

<a href="https://github.com/Dev-hari1433/Tinywow/tree/main/app"><img src="assets/v2/badges/nextjs.svg" height="26" alt="Next.js"></a> <a href="https://github.com/Dev-hari1433/Starlink/blob/main/client/src/App.tsx"><img src="assets/v2/badges/react.svg" height="26" alt="React"></a> <a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/server/src/transcoding/Transcoder.ts"><img src="assets/v2/badges/ffmpeg.svg" height="26" alt="FFmpeg"></a> <a href="https://github.com/Dev-hari1433/Tinywow/blob/main/lib/engines/pdf.ts"><img src="assets/v2/badges/sharp.svg" height="26" alt="sharp"></a>

<a href="https://tinyclone-lake.vercel.app"><img src="assets/v2/buttons/live.svg" height="36" alt="Live demo"></a> <a href="https://github.com/Dev-hari1433/Tinywow"><img src="assets/v2/buttons/source.svg" height="36" alt="Source code"></a>

<br clear="all">

<a href="https://audit-to-action.vercel.app"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/v2/demos/still/accesstrack.webp"><img src="assets/v2/demos/accesstrack.webp" width="440" align="right" alt="Animated demo of AccessTrack: the citizen, auditor and building pages"></picture></a>

### AccessTrack

Follows an accessibility problem in a building from a citizen’s report to a verified repair, with an owner, a deadline and photos.

**AI can flag a blurry photo but never close an issue.** Only a human auditor can. Voice reports work in eight languages.

<a href="https://github.com/Dev-hari1433/Tinywow/tree/main/app"><img src="assets/v2/badges/nextjs.svg" height="26" alt="Next.js"></a> <a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/server/src/infra/SupabaseRepository.ts"><img src="assets/v2/badges/supabase.svg" height="26" alt="Supabase"></a> <a href="https://github.com/Dev-hari1433/Audit-to-action/blob/main/components/leaflet-map.tsx"><img src="assets/v2/badges/leaflet.svg" height="26" alt="Leaflet"></a> <a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/server/src/validators/torrentValidator.ts"><img src="assets/v2/badges/zod.svg" height="26" alt="Zod"></a>

<a href="https://audit-to-action.vercel.app"><img src="assets/v2/buttons/live.svg" height="36" alt="Live demo"></a> <a href="https://github.com/Dev-hari1433/Audit-to-action"><img src="assets/v2/buttons/source.svg" height="36" alt="Source code"></a>

<br clear="all">

## Tools I build with

Click a badge to see that tool at work in my code.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v2/wall-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/v2/wall-light.svg">
  <img src="assets/v2/wall-dark.svg" width="100%" alt="Official logos of the tools below, scrolling past">
</picture>

**Languages**<br>
<a href="https://github.com/Dev-hari1433/Stark-Browser/tree/main/android"><img src="assets/v2/badges/kotlin.svg" height="32" alt="Kotlin"></a>
<a href="https://github.com/Dev-hari1433/Stark-Browser/tree/main/crates"><img src="assets/v2/badges/rust.svg" height="32" alt="Rust"></a>
<a href="https://github.com/Dev-hari1433/torrent-streamer-mobile/tree/main/go-engine"><img src="assets/v2/badges/go.svg" height="32" alt="Go"></a>
<a href="https://github.com/Dev-hari1433/Starlink/tree/main/client/src"><img src="assets/v2/badges/typescript.svg" height="32" alt="TypeScript"></a>
<a href="https://github.com/Dev-hari1433/NM-AI-BlogNest-API/tree/main/Code%20Files"><img src="assets/v2/badges/javascript.svg" height="32" alt="JavaScript"></a>
<a href="https://github.com/Dev-hari1433/RAG-VOICE/blob/main/rag_voice.py"><img src="assets/v2/badges/python.svg" height="32" alt="Python"></a>

**Interfaces**<br>
<a href="https://github.com/Dev-hari1433/torrent-streamer-mobile/tree/main/android-app"><img src="assets/v2/badges/android.svg" height="32" alt="Android"></a>
<a href="https://github.com/Dev-hari1433/Stark-Browser/tree/main/android"><img src="assets/v2/badges/compose.svg" height="32" alt="Jetpack Compose"></a>
<a href="https://github.com/Dev-hari1433/Starlink/blob/main/client/src/App.tsx"><img src="assets/v2/badges/react.svg" height="32" alt="React"></a>
<a href="https://github.com/Dev-hari1433/Tinywow/tree/main/app"><img src="assets/v2/badges/nextjs.svg" height="32" alt="Next.js"></a>
<a href="https://github.com/Dev-hari1433/Audit-to-action/blob/main/app/globals.css"><img src="assets/v2/badges/tailwind.svg" height="32" alt="Tailwind CSS"></a>
<a href="https://github.com/Dev-hari1433/Starlink/blob/main/client/vite.config.ts"><img src="assets/v2/badges/vite.svg" height="32" alt="Vite"></a>
<a href="https://github.com/Dev-hari1433/Starlink/blob/main/client/src/App.tsx"><img src="assets/v2/badges/motion.svg" height="32" alt="Motion"></a>
<a href="https://github.com/Dev-hari1433/legal-vault/tree/main/components/ui"><img src="assets/v2/badges/radix.svg" height="32" alt="Radix UI"></a>
<a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/client/app/providers.tsx"><img src="assets/v2/badges/reactquery.svg" height="32" alt="TanStack Query"></a>
<a href="https://github.com/Dev-hari1433/Starlink/blob/main/client/src/store/useTransferStore.ts"><img src="assets/v2/badges/zustand.svg" height="32" alt="Zustand"></a>
<a href="https://github.com/Dev-hari1433/legal-vault/blob/main/components/ui/form.tsx"><img src="assets/v2/badges/hookform.svg" height="32" alt="React Hook Form"></a>
<a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/server/src/validators/torrentValidator.ts"><img src="assets/v2/badges/zod.svg" height="32" alt="Zod"></a>
<a href="https://github.com/Dev-hari1433/Audit-to-action/blob/main/components/leaflet-map.tsx"><img src="assets/v2/badges/leaflet.svg" height="32" alt="Leaflet"></a>

**Servers, media and networking**<br>
<a href="https://github.com/Dev-hari1433/Online-torrent-streamer/tree/main/server"><img src="assets/v2/badges/node.svg" height="32" alt="Node.js"></a>
<a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/server/src/index.ts"><img src="assets/v2/badges/express.svg" height="32" alt="Express"></a>
<a href="https://github.com/Dev-hari1433/torrent-streamer/blob/main/backend/src/server.ts"><img src="assets/v2/badges/fastify.svg" height="32" alt="Fastify"></a>
<a href="https://github.com/Dev-hari1433/Stark-Browser/blob/main/crates/browser-net/Cargo.toml"><img src="assets/v2/badges/tokio.svg" height="32" alt="Tokio"></a>
<a href="https://github.com/Dev-hari1433/Starlink/tree/main/client/src"><img src="assets/v2/badges/webrtc.svg" height="32" alt="WebRTC"></a>
<a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/server/src/torrent/TorrentSession.ts"><img src="assets/v2/badges/webtorrent.svg" height="32" alt="WebTorrent"></a>
<a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/server/src/transcoding/Transcoder.ts"><img src="assets/v2/badges/ffmpeg.svg" height="32" alt="FFmpeg"></a>
<a href="https://github.com/Dev-hari1433/Tinywow/blob/main/lib/engines/pdf.ts"><img src="assets/v2/badges/sharp.svg" height="32" alt="sharp"></a>
<a href="https://github.com/Dev-hari1433/NM-AI-BlogNest-API/blob/main/Code%20Files/controllers/authController.js"><img src="assets/v2/badges/jwt.svg" height="32" alt="JSON Web Tokens"></a>

**Data**<br>
<a href="https://github.com/Dev-hari1433/Stark-Browser/tree/main/crates/browser-storage"><img src="assets/v2/badges/sqlite.svg" height="32" alt="SQLite"></a>
<a href="https://github.com/Dev-hari1433/legal-vault/tree/main/supabase/migrations"><img src="assets/v2/badges/postgresql.svg" height="32" alt="PostgreSQL"></a>
<a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/server/src/infra/SupabaseRepository.ts"><img src="assets/v2/badges/supabase.svg" height="32" alt="Supabase"></a>
<a href="https://github.com/Dev-hari1433/NM-AI-BlogNest-API/blob/main/Code%20Files/config/db.js"><img src="assets/v2/badges/mongodb.svg" height="32" alt="MongoDB"></a>
<a href="https://github.com/Dev-hari1433/NM-AI-BlogNest-API/blob/main/Code%20Files/config/db.js"><img src="assets/v2/badges/mongoose.svg" height="32" alt="Mongoose"></a>
<a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/server/src/infra/RedisStore.ts"><img src="assets/v2/badges/redis.svg" height="32" alt="Redis"></a>
<a href="https://github.com/Dev-hari1433/RAG-VOICE/blob/main/rag_voice.py"><img src="assets/v2/badges/qdrant.svg" height="32" alt="Qdrant"></a>

**AI**<br>
<a href="https://github.com/Dev-hari1433/NM-AI-BlogNest-API/blob/main/Code%20Files/config/gemini.js"><img src="assets/v2/badges/gemini.svg" height="32" alt="Gemini API"></a>
<a href="https://github.com/Dev-hari1433/RAG-VOICE/blob/main/rag_voice.py"><img src="assets/v2/badges/langchain.svg" height="32" alt="LangChain"></a>
<a href="https://github.com/Dev-hari1433/RAG-VOICE/blob/main/rag_voice.py"><img src="assets/v2/badges/streamlit.svg" height="32" alt="Streamlit"></a>

**Building and shipping**<br>
<a href="https://github.com/Dev-hari1433/Stark-Browser/tree/main/android"><img src="assets/v2/badges/gradle.svg" height="32" alt="Gradle"></a>
<a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/Dockerfile"><img src="assets/v2/badges/docker.svg" height="32" alt="Docker"></a>
<a href="https://github.com/Dev-hari1433/Stark-Browser/tree/main/.github/workflows"><img src="assets/v2/badges/actions.svg" height="32" alt="GitHub Actions"></a>
<a href="https://github.com/Dev-hari1433/Starlink/tree/main/cloudflare"><img src="assets/v2/badges/workers.svg" height="32" alt="Cloudflare Workers"></a>
<a href="https://github.com/Dev-hari1433/Audit-to-action/blob/main/vercel.json"><img src="assets/v2/badges/vercel.svg" height="32" alt="Vercel"></a>
<a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/render.yaml"><img src="assets/v2/badges/render.svg" height="32" alt="Render"></a>
<a href="https://github.com/Dev-hari1433/legal-vault/blob/main/netlify.toml"><img src="assets/v2/badges/netlify.svg" height="32" alt="Netlify"></a>
<a href="https://github.com/Dev-hari1433/Starlink/blob/main/playwright.config.ts"><img src="assets/v2/badges/playwright.svg" height="32" alt="Playwright"></a>
<a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/client/eslint.config.mjs"><img src="assets/v2/badges/eslint.svg" height="32" alt="ESLint"></a>
<a href="https://github.com/Dev-hari1433/Online-torrent-streamer/blob/main/client/postcss.config.js"><img src="assets/v2/badges/postcss.svg" height="32" alt="PostCSS"></a>
<img src="assets/v2/badges/git.svg" height="32" alt="Git">

## On GitHub

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/skyline-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/skyline-light.svg">
  <img src="assets/generated/skyline-dark.svg" width="100%" alt="My contributions over the last year drawn as a city, with one building per active day">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/overview-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/overview-light.svg">
  <img src="assets/generated/overview-dark.svg" width="415" alt="Contributions, active days, longest streak and public repositories in the last 12 months">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/languages-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/languages-light.svg">
  <img src="assets/generated/languages-dark.svg" width="415" alt="Languages in my public repositories by size of code">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/snake-light.svg">
  <img src="assets/generated/snake-dark.svg" width="834" alt="A snake eating its way through my contribution graph">
</picture>

</div>

<details>
<summary><b>Contributions per day, last 90 days</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/activity-light.svg">
  <img src="assets/generated/activity-dark.svg" width="100%" alt="Contributions per day over the last 90 days">
</picture>

</details>

<details>
<summary><b>More projects</b></summary>
<br>

| Project | What it does | Built with |
|---|---|---|
| **[AI BlogNest API](https://github.com/Dev-hari1433/NM-AI-BlogNest-API)** | Blog backend that finds posts by meaning, with 768-dimension vector search and four access roles | <img src="assets/v2/badges/express.svg" height="24" alt="Express"> <img src="assets/v2/badges/mongodb.svg" height="24" alt="MongoDB"> <img src="assets/v2/badges/gemini.svg" height="24" alt="Gemini API"> <img src="assets/v2/badges/jwt.svg" height="24" alt="JSON Web Tokens"> |
| **[Voice RAG](https://github.com/Dev-hari1433/RAG-VOICE)** | Ask a PDF a question and hear the answer | <img src="assets/v2/badges/python.svg" height="24" alt="Python"> <img src="assets/v2/badges/qdrant.svg" height="24" alt="Qdrant"> <img src="assets/v2/badges/streamlit.svg" height="24" alt="Streamlit"> <img src="assets/v2/badges/langchain.svg" height="24" alt="LangChain"> |
| **[LegacyVault](https://github.com/Dev-hari1433/legal-vault)** ([demo](https://legal-vault-coral.vercel.app)) | Keeps documents, wishes and emergency contacts ready for the people you trust | <img src="assets/v2/badges/nextjs.svg" height="24" alt="Next.js"> <img src="assets/v2/badges/supabase.svg" height="24" alt="Supabase"> <img src="assets/v2/badges/radix.svg" height="24" alt="Radix UI"> |
| **[TechNeuro Codefest ’26](https://github.com/Dev-hari1433/techneuro-codefest-26)** ([demo](https://techneuro-codefest-26.vercel.app)) | Event site and registration for a college symposium | <img src="assets/v2/badges/react.svg" height="24" alt="React"> <img src="assets/v2/badges/vite.svg" height="24" alt="Vite"> <img src="assets/v2/badges/supabase.svg" height="24" alt="Supabase"> |

</details>

<details>
<summary><b>How I work</b></summary>
<br>

- **Keep the work on the device.** A server that never gets the data cannot lose it.
- **A helper must not hold things up.** Stark's blocker has 50 ms to answer, then the page loads anyway.
- **Publish the number with its conditions.** Speeds come with the machine and the line they were measured on.
- **Say what does not work yet.** TinyClone lists its 43 missing tools instead of faking a result.

</details>

## Get in touch

Working on something private, local-first or peer-to-peer? [Write to me](mailto:hhari64099@gmail.com) or find me on [LinkedIn](https://www.linkedin.com/in/hariharan-developer143).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v2/footer-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/v2/footer-light.svg">
  <img src="assets/v2/footer-dark.svg" width="100%" alt="Thanks for stopping by. A train crosses the city.">
</picture>

<sub>Logos belong to their owners and show which tools are used here. The film in the Lumora demo is Sintel, © Blender Foundation, CC BY 3.0. The Go gopher was designed by Renée French, CC BY 4.0.</sub>
