<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
    <img src="./assets/hero-light.svg" alt="Muhammad Umer Qureshi — Software Engineer: Full-Stack Systems, Backend Engineering &amp; Local-First AI" />
  </picture>

  <p>
    <a href="https://muhammadumerqureshi.vercel.app">Portfolio</a>
    &nbsp;&middot;&nbsp;
    <a href="mailto:umertheking19@gmail.com">umertheking19@gmail.com</a>
    &nbsp;&middot;&nbsp;
    <a href="https://github.com/UmerCodes19?tab=repositories">Repositories</a>
  </p>
</div>

<br />

I design and build full-stack web applications, backend APIs, cross-platform desktop and mobile software, and **local-first AI systems** with a focus on clean database architecture, predictable APIs, and practical privacy.

- **Full-Stack &amp; Backend Engineering** — Designing REST and SSE services, relational schemas, and responsive interfaces with FastAPI, Express, Next.js, and React.
- **Local-First AI &amp; RAG** — Building on-device retrieval pipelines (`sqlite-vec`), local inference workflows (Ollama), speech-to-text sidecars (`openai-whisper`), and read-only NL-to-SQL agents (`sqlglot`).
- **Agents, Automation &amp; Tooling** — Shipping grounded research pipelines, citation verification, and structured LLM orchestration.
- **Desktop &amp; Cross-Platform Apps** — Delivering native-feeling tools in Electron, Flutter, and C# WPF.

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" />
    <img src="./assets/divider-light.svg" alt="" />
  </picture>
</div>

### Selected Work

#### [OffCourse](https://github.com/UmerCodes19/OffCourse)
Local-first digital study journal that ingests PDFs, Word/PowerPoint documents, and web articles into a `better-sqlite3` + `sqlite-vec` vector store managed with Drizzle ORM. Supports cited RAG inquiry, dedicated studio windows for quizzes, `@xyflow/react` mind maps, and Anki `.apkg` export, with Electron `safeStorage`-encrypted provider keys and offline Ollama support.

<sub><code>Electron 39</code> &middot; <code>React 19</code> &middot; <code>TypeScript</code> &middot; <code>sqlite-vec</code> &middot; <code>Drizzle ORM</code> &middot; <code>Vercel AI SDK</code> &middot; <code>Ollama</code></sub>

<br />

#### [QueryTalk](https://github.com/UmerCodes19/QueryTalk)
Local-first natural-language-to-SQL agent that translates plain-English questions into validated `SELECT` queries, explains its reasoning, and renders results as sortable tables and Recharts visualizations. Enforces multi-layer read-only guardrails—intent pre-checks, `sqlglot` AST parsing, stacked-statement rejection, `?mode=ro` SQLite, and row/timeout caps—across SQLite, PostgreSQL, and MySQL.

<sub><code>FastAPI</code> &middot; <code>React 19</code> &middot; <code>sqlglot</code> &middot; <code>SQLAlchemy</code> &middot; <code>CodeMirror</code> &middot; <code>Ollama</code> &middot; <code>Docker</code></sub>

<br />

#### [DeepDive](https://github.com/UmerCodes19/DeepDive)
Grounded research synthesis assistant pairing academic literature search (arXiv, Semantic Scholar) with live web search (Tavily, Serper) to stream cited reports over Server-Sent Events. Enforces server-side search budgets, `RobotsChecker` compliance, per-domain rate limiting, and `sanitize_citations` verification across Gemini, OpenAI, and Ollama.

<sub><code>FastAPI</code> &middot; <code>Next.js 16</code> &middot; <code>TypeScript</code> &middot; <code>SSE</code> &middot; <code>Pydantic</code> &middot; <code>Ollama</code></sub>

<br />

#### [Trace](https://github.com/UmerCodes19/Trace)
Campus Lost &amp; Found ecosystem for Bahria University uniting a Flutter mobile app, an Express 5 REST API, a Next.js 16 web portal, and a `discord.js` v14 bot. Combines Firebase Authentication, Gemini-assisted item matching, Cloudinary media hosting, Supabase persistence, and QR/`otplib` handover verification. &mdash; [Live Portal](https://trace-landing-omega.vercel.app)

<sub><code>Flutter</code> &middot; <code>Express 5</code> &middot; <code>Next.js 16</code> &middot; <code>Supabase</code> &middot; <code>Firebase</code> &middot; <code>Gemini AI</code></sub>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" />
    <img src="./assets/divider-light.svg" alt="" />
  </picture>
</div>

### Additional Systems

- **[MinuteMan](https://github.com/UmerCodes19/MinuteMan)** — Privacy-first meeting note-taker pairing Electron 31 with a zero-port Python stdin/stdout sidecar for Windows WASAPI loopback capture, on-device `openai-whisper` transcription, Ollama summarization, and `safeStorage` encryption.
- **[MaiRA](https://github.com/UmerCodes19/MaiRA)** — Browser AI companion rendering Live2D Cubism models with PixiJS (`pixi-live2d-display`), Three.js/Vanta backdrops, Puter.js neural TTS with Web Audio `AnalyserNode` lip-sync, and OpenRouter chat. &mdash; [Live Demo](https://maira-sigma.vercel.app)
- **[RahnumAI](https://github.com/UmerCodes19/RahnumAI)** — React 19 + Vite frontend (`rahnumai/`) for an AI-powered LMS and academic portal, featuring role-based dashboards, ApexCharts/Recharts analytics, Three.js/GSAP visuals, and a built-in mock API alongside a Django REST client.

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" />
    <img src="./assets/divider-light.svg" alt="" />
  </picture>
</div>

### Core Stack

- **Languages** &mdash; TypeScript, JavaScript, Python, Dart, SQL
- **Frontend &amp; Apps** &mdash; React 19, Next.js 16, Vite, Tailwind CSS v4, Electron, Flutter
- **Backend &amp; Data** &mdash; FastAPI, Express 5, SQLAlchemy, Drizzle ORM, PostgreSQL, SQLite (`sqlite-vec`), Supabase, Firebase, Docker
- **AI &amp; Tooling** &mdash; Ollama, Vercel AI SDK, OpenAI / Gemini / OpenRouter APIs, `openai-whisper`, `sqlglot`, SSE

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" />
    <img src="./assets/divider-light.svg" alt="" />
  </picture>
</div>

### Activity &amp; Languages

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/stats-light.svg" />
    <img src="./assets/stats-light.svg" alt="GitHub activity summary and language distribution for UmerCodes19" />
  </picture>
</div>

<br />

<div align="center">
  <sub>
    Muhammad Umer Qureshi &middot;
    <a href="https://muhammadumerqureshi.vercel.app">muhammadumerqureshi.vercel.app</a> &middot;
    <a href="mailto:umertheking19@gmail.com">umertheking19@gmail.com</a>
  </sub>
</div>
