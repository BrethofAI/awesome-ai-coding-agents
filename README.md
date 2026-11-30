# awesome-ai-coding-agents

> Honest comparison of AI coding assistants in October 2026. What each one does well, what it does badly, which to pick for your situation. No sponsored placements, no affiliate links, no paid rankings.

Maintained by [Brethof AI](https://brethof.ai). Companion to [awesome-llms-txt](https://github.com/BrethofAI/awesome-llms-txt) — this list goes deeper on one category.

---

## Quick decision tree

Pick by what matters to you. (Top to bottom — first match wins.)

- **Want a desktop chat app that also runs a coding agent (Claude Code) and MCP?** → **[Claude Desktop](#claude-desktop)**
- **Want the same Claude power but in your terminal / CI?** → **[Claude Code](#claude-code)**
- **Already pay for ChatGPT (Plus or above) and want a terminal agent?** → **[OpenAI Codex CLI](#codex-cli)**
- **Want a capable terminal agent with a free tier?** → **[Antigravity CLI (Google Antigravity)](#antigravity-cli)**
- **On Google Cloud / Gemini Code Assist Standard or Enterprise and want an open-source terminal agent?** → **[Gemini CLI](#gemini-cli)**
- **Want it free + open source?** → **[OpenCode](#opencode)** / **[Cline](#cline)** / **[Kilo Code](#kilo-code)** / **[goose](#goose)** / **[Pi](#pi)** / **[Aider](#aider)**
- **Want a minimal harness you extend yourself (plugins / extensions)?** → **[Pi](#pi)** / **[DeepSeek Harness (dsh)](#deepseek-harness)**
- **Need to run 100% locally with your own LLM?** → **[OpenCode](#opencode)** / **[Cline](#cline)** / **[goose](#goose)** / **[Pi](#pi)** / **[Qwen Code](#qwen-code)** / **[Aider](#aider)**
- **Want frontier models picked for you, remote machines (orbs) and shared team threads?** → **[Amp](#amp)**
- **Already pay for GitHub and want zero setup?** → **[GitHub Copilot](#github-copilot)**
- **Want a polished IDE replacement (closed-source)?** → **[Cursor](#cursor)** / **[Devin Desktop (formerly Windsurf)](#devin-desktop)** / **[Qoder (incl. Qoder CLI)](#qoder)**
- **Enterprise with a massive monorepo and code-search needs?** → **[Sourcegraph Cody (Enterprise only)](#sourcegraph-cody)**
- **Heavy AWS stack, moving off Amazon Q Developer, or want a spec before code?** → **[Kiro (successor to Amazon Q Developer)](#kiro)**
- **Standardised on Qwen models?** → **[Qwen Code](#qwen-code)** / **[Qoder (incl. Qoder CLI)](#qoder)**
- **Using DeepSeek models?** → **[DeepSeek Harness (dsh)](#deepseek-harness)**
- **On a MiniMax M Plan / Token Plan?** → **[MiniMax Code](#minimax-code)**
- **In the Tencent Cloud / WeChat ecosystem?** → **[CodeBuddy (Tencent Cloud)](#codebuddy)**
- **Want your coding agent to test the app it built (web, Android, iOS)?** → **[agent-qa](#agent-qa)**

---

## Head-to-head comparison (October 2026)

| Dimension | Aider | Amp | Antigravity CLI (Google Antigravity) | Atlarix | Claude Code | Claude Desktop | Cline | CodeBuddy (Tencent Cloud) | Continue (discontinued) | Cursor | DeepSeek Harness (dsh) | Devin Desktop (formerly Windsurf) | Gemini CLI | GitHub Copilot | goose | Kilo Code | Kiro (successor to Amazon Q Developer) | Mel – the agentic terminal | MiniMax Code | Mixdog | Octuo | Open Interpreter | OpenAI Codex CLI | OpenCode | Orbi | Pi | Qoder (incl. Qoder CLI) | Qwen Code | Reliant | SCODE | Sourcegraph Cody (Enterprise only) | Tale | YYLO |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Pricing tiers (no prices — see each vendor)** | Free (open source; you pay your model provider) | Hobby (free), Individual (Megawatt / Gigawatt), Teams, Enterprise; paid credits at API prices beyond a tier ([pricing](https://ampcode.com/pricing)) | Free individual quota, Google AI Pro, Google AI Ultra (AI-credit overages on Pro/Ultra); teams via Gemini Enterprise (Google Cloud) ([pricing](https://antigravity.google/pricing)) | Free (own keys, local models, free Auto), Pro, pay-as-you-go credit for Atlarix Core ([pricing](https://atlarix.dev/pricing)) | Pro, Max (5x / 20x), Team, Enterprise (not Free); or Console / API billing; or via a cloud provider ([pricing](https://claude.com/pricing)) | Free (chat only), Pro, Max (5x / 20x), Team, Enterprise — Claude Code and Cowork need Pro or above ([pricing](https://claude.com/pricing)) | Open Source (free, BYOK or Cline usage billing), Enterprise; optional ClinePass ([pricing](https://cline.bot/pricing)) | Free, Pro, Team (credits) ([pricing](https://www.codebuddy.ai/pricing)) | Discontinued (code stays free under Apache 2.0) | Hobby (free), Individual (Pro / Pro+ / Ultra), Teams (Standard / Premium seats), Enterprise, plus a Start plan (India only) ([pricing](https://cursor.com/pricing)) | Free (open source); you pay your model provider (DeepSeek API is pay-as-you-go) | Free, Pro, Max, Teams, Enterprise ([pricing](https://devin.ai/pricing)) | Code Assist Standard / Enterprise licence, Vertex AI, or paid Gemini API key (free & Google AI Pro/Ultra sign-in ended 2026-06-18 → Antigravity CLI) | Free, Student, Pro, Pro+, Max, Business, Enterprise (Pro free for eligible teachers / OSS maintainers) ([pricing](https://github.com/features/copilot/plans)) | Free (open source); you pay your model provider | Free & Open Source, Teams, Enterprise; optional Kilo Pass ([pricing](https://kilo.ai/pricing)) | Free, Pro, Pro+, Pro Max, Power, Enterprise (Amazon Q Developer: no new signups since 2026-05-15) ([pricing](https://kiro.dev/pricing)) | — | Free (open-source CLI with BYOK); MiniMax M Plan (Go, Explore, Build) / Token Plan ([pricing](https://www.minimax.io/m-plan)) | — | — | — | CLI/IDE included in ChatGPT Plus, Pro, Business, Edu, Enterprise (Free & Go: desktop app only); or API-key billing ([pricing](https://learn.chatgpt.com/docs/pricing)) | Free (open source); optional [OpenCode Zen](https://opencode.ai/zen) (pay-as-you-go), [Go / Go Plus](https://opencode.ai/go) subscriptions, [Enterprise](https://opencode.ai/enterprise) | — | Free (open source); you pay your model provider or use a subscription via `/login` | Free, Pro, Pro+, Ultra; Teams, Enterprise (credits) ([pricing](https://qoder.com/pricing)) | Free (open source); you pay your model provider | — | — | Enterprise only (Cody Free / Pro ended 2025-07-23) | — | — |
| **Open source** | Apache 2.0 ✅ | Closed (Amp Inc.) | Closed (CLI repo is README/changelog only); Python SDK Apache 2.0 but needs a compiled runtime | Closed (NorahLabs); installers in a public releases repo | Closed — public repo has changelog, plugins and issues only (all rights reserved) | Closed (Anthropic) | Apache 2.0 ✅ | Closed (Tencent; proprietary CLI licence) | Apache 2.0 — read-only, unmaintained | Closed (VS Code fork) | MIT ✅ | Closed (Cognition; VS Code-based) | Apache 2.0 ✅ | Closed (Microsoft) | Apache 2.0 ✅ | MIT ✅ | Closed (AWS) | — | MIT ✅ (CLI; desktop app closed) | — | — | — | Apache 2.0 ✅ | MIT ✅ | — | MIT ✅ | Closed (Alibaba) | Apache 2.0 ✅ | — | — | Closed; last public client source archived 2025-08-01 | — | — |
| **Bring your own model** | Yes — any LLM via LiteLLM | Amp picks the models; Model Routing sends them through your own keys, subscriptions (ChatGPT), Bedrock / Google Cloud, OpenRouter or custom URLs | Model menu (Gemini; third-party models on Ultra); CLI accepts your own Gemini API key; no other BYOK | Yes — own keys (OpenAI, Anthropic, Google, DeepSeek, OpenRouter and others), plus Atlarix Auto and Core | Claude models only — Anthropic, Amazon Bedrock, Claude Platform on AWS, Google Cloud's Agent Platform, Microsoft Foundry, or an LLM gateway | No — Claude models only (Enterprise can route via Google Cloud's Agent Platform or an LLM gateway) | Yes — OpenAI, Anthropic, Google and others (BYOK) | Yes in the CLI — custom OpenAI-format models via models.json | Yes (final release) | Chat only — OpenAI, Anthropic, Google, Azure, Bedrock keys; Tab stays on Cursor models | Yes — DeepSeek, Anthropic, OpenAI, Kimi, GLM and custom OpenAI/Anthropic-format endpoints | Model menu + Adaptive router; BYOK not documented in current Devin docs | Gemini models (Google account, Gemini API, Vertex AI) | Model picker; BYOK for any compatible provider in VS Code, Copilot CLI and the Copilot app | Yes — 15+ providers, custom OpenAI/Anthropic/Ollama-compatible providers, subscriptions via ACP | Yes — BYOK, or 500+ models via Kilo | Multi-provider menu (Anthropic, OpenAI, open-weight); BYOK not documented | — | Yes — any provider with base URL + API format (no MiniMax login needed) | — | — | — | Yes — custom model providers in config.toml | Yes — models.dev provider catalog plus custom providers | — | Yes — 15+ providers, custom providers via `models.json` or extensions | Yes — preset providers + OpenAI/Anthropic-compatible endpoints (CLI: individual plans) | Yes — OpenAI, Anthropic, Gemini and Qwen APIs; any third-party provider | — | — | Yes (admin-configured) — BYOK via providerOverrides: OpenAI-compatible, Bedrock, Azure OpenAI, Anthropic, Fireworks, Google, OpenAI, HF TGI | — | — |
| **Local LLM support** | Yes (Ollama, llama.cpp, vLLM, LM Studio) | Not documented (custom OpenAI/Anthropic-compatible URL connections exist; local use not described) | No in CLI / desktop / IDE (Antigravity SDK only) | Yes — Ollama, LM Studio | No — Anthropic doesn't support routing to non-Claude models | No | Yes — Ollama, LM Studio | Yes in the CLI — OpenAI-format local endpoints (e.g. Ollama) via models.json | Yes (final release; unmaintained) | No official support — every request, even BYOK, goes through Cursor's backend | Yes — via Ollama (`ollama launch dsh`) or custom local endpoints | Not documented | No — only an experimental local Gemma model for routing decisions | Yes — VS Code (Ollama extension, offline without a plan) and Copilot CLI (Ollama / vLLM / Foundry Local) | Yes — Ollama, LM Studio, Docker Model Runner, Ramalama | Yes — Ollama, LM Studio | Not documented | — | Yes — custom/local models via `mcode provider add` | — | — | — | Yes — `--oss` with Ollama or LM Studio | Yes — Ollama, LM Studio, vLLM (auto-discovered) | — | Yes — llama.cpp router; Ollama, LM Studio, vLLM, SGLang via `models.json` | Not documented | Yes — Ollama, vLLM | — | — | Self-hosted models via OpenAI-compatible / HF TGI endpoints (site admin) | — | — |
| **Multi-file edits / refactor** | Good — git-aware, edits in commits | Agentic — modes plus Search / Oracle / Librarian subagents | Agentic; subagents, background agents, walkthrough artifacts | Agentic (Build/Debug modes; edits approved hunk by hunk; parallel sub-agents) | Excellent — agentic, plans + executes across many files | Excellent — Code tab runs Claude Code (parallel sessions, visual diff review) | Agentic | Agentic (sub-agents, agent teams) | Good (final release) | Strong (Agent mode) | Agentic (Standard mode: file editing, shell, search, planning) | Strong (Devin Local agent, replaced Cascade; same harness as Devin CLI) | Agentic | Good (Agent mode in IDEs; Copilot CLI; Copilot app parallel sessions) | Agentic (Developer extension: shell + file editing) | Agentic | Spec-driven: requirements → design → tasks, then the agent implements | — | Agentic (plans, permissions, session recovery) | — | — | — | Agentic, sandboxed | Agentic (`build` agent; `plan` agent that does not edit project files) | — | Agentic; minimal by design (no built-in sub-agents or plan mode — add via extensions) | Agentic — Quest mode, plan and goal modes, subagents | Agentic (subagents, agent teams) | — | — | Good with codebase search backing | — | — |
| **Codebase awareness** | Repo-map (deterministic, no embeddings) | Search subagent, AGENTS.md, Librarian for external code | AGENTS.md / GEMINI.md rules; code search | ripgrep search of the open folder; no index or embeddings | Reads files on demand, very strong with hooks | Code tab: Claude Code reads the repo on demand; chat/Cowork: local folder access + MCP | @-mentions, research subagents, Memory Bank (no embeddings index) | Cross-file understanding; memory; large-codebase / monorepo guidance | Indexed embeddings + custom retrievers (final release) | Local Instant Grep index + Explore subagent (no stored codebase embeddings) | LSP navigation subsystem | RAG-based indexing + Fast Context retrieval | 1M-token context window | Indexed for paid users | `.goosehints` / AGENTS.md; code analysis in the Developer extension | Opt-in Codebase Indexing (semantic search with embeddings) | Steering files + specs | — | Unverified | — | — | — | AGENTS.md project instructions | AGENTS.md instructions, references to outside directories (V2 dropped LSP diagnostics) | — | AGENTS.md / SYSTEM.md, skills; context controlled via extensions | Repo Wiki, knowledge base, memory, AGENTS.md | LSP integration, auto-memory | — | — | Sourcegraph code graph and code search across all repos | — | — |
| **Visual / image input** | Yes — images and web pages for vision-capable models | Yes — paste (Ctrl+V) or drag images into the CLI | Yes — paste images into the CLI prompt | Yes — pasted or attached images go to vision-capable models | Yes — drag-and-drop, paste (Ctrl+V; Alt+V on Windows) or file path | Yes — drag in screenshots, PDFs, images for visual debugging | Yes — images, PDFs, CSV/Excel attachments with multimodal models | Yes — images for vision models (CLI) | Yes, with vision-capable models (final release) | Yes — drag-and-drop or paste images into the prompt | Yes — per-model image input setting | Unverified | Yes — images, PDFs, sketches | Yes — images/PDFs in Copilot CLI with vision models | Unverified | Unverified | Unverified | — | Unverified (CLI) | — | — | — | Yes — `--image` | Yes — image attachments (PNG, JPEG, GIF, WebP) for image-capable models | — | Yes — paste or drag into a compatible terminal | Yes — images and PDFs (CLI) | Unverified | — | — | No | — | — |
| **IDE coverage** | Terminal CLI (works alongside any editor) | Terminal CLI; web; macOS / iOS apps; editor connection for VS Code, Cursor, Windsurf, Zed, Neovim | Terminal CLI (`agy`); Antigravity 2.0 desktop; Antigravity IDE; VS Code, Visual Studio, JetBrains, Zed, Xcode extensions | Desktop app (macOS, Windows, Linux); CLI; VS Code, Cursor, Kiro, Windsurf, VSCodium; Zed and JetBrains via ACP; Chrome extension; PR reviewer; GitHub Actions cloud agent | Terminal CLI; VS Code + JetBrains; desktop app; web (claude.ai/code); iOS/Android; Slack; GitHub Actions / GitLab CI | Editor-agnostic — works alongside any IDE via filesystem MCP; includes Claude Code | VS Code, Cursor, Windsurf, VSCodium, Antigravity, JetBrains; CLI; desktop app (beta: macOS, Windows, Linux); Kanban; SDK | CodeBuddy IDE; VS Code + JetBrains plugins; CodeBuddy Code CLI; Zed via ACP | VS Code, JetBrains, CLI (final release) | Standalone IDE (VS Code fork) + Agents Window; Cursor CLI; JetBrains via ACP; Cloud Agents on web / iOS | Local Web UI; desktop app (macOS, Windows); no IDE plugin | Standalone IDE (VS Code-based); Devin CLI; ACP agents; JetBrains via ACP (legacy Windsurf plugins in maintenance mode) | Terminal CLI; VS Code companion; JetBrains + Zed via ACP | VS Code, Visual Studio, JetBrains, Eclipse, Xcode, Neovim; Copilot CLI; Copilot app (desktop) | Desktop app; CLI; API (no IDE plugin documented) | VS Code, JetBrains, CLI, cloud | Kiro IDE, Kiro CLI, web, iOS, Kiro Crew; ACP editors | — | Terminal CLI; ACP editors; desktop app | — | — | — | Terminal CLI; VS Code / Cursor / Windsurf extension; Xcode + JetBrains integrations; ChatGPT desktop app (macOS, Windows, Linux preview) | Terminal TUI; desktop app; web UI; ACP agent for Zed and other ACP clients (no IDE extension in V2 docs) | — | Terminal TUI; print/JSON, RPC, SDK | Qoder IDE (macOS, Windows); JetBrains plugin; Qoder CLI; ACP | Terminal CLI; VS Code (beta), Zed, JetBrains; desktop app | — | — | VS Code, JetBrains, Visual Studio (experimental), web, Cody CLI | — | — |
| **Privacy posture** | You pick the API; can be 100% local with Ollama | No training unless you opt in (never on Enterprise); minimal data retention with providers; SOC 2 Type II | Individual: interactions used to improve Google products (human review possible; opt-out in Settings); Enterprise: Google Cloud terms | Own keys and local models bypass Atlarix servers; Core goes through Atlarix's proxy (not logged or retained); free Auto prompts are shared with the serving providers (asked first) | Account-dependent: Free / Pro / Max under Consumer Terms (training if the setting is on); Team / Enterprise / API under Commercial Terms (no training, 30-day retention) | Account-dependent: Free / Pro / Max under Consumer Terms (training if the setting is on); Team / Enterprise / API under Commercial Terms (no training) | BYOK — code goes to the provider you choose; can be fully local | Unverified — docs state only general measures; CLI README: feedback not used for model training | 100% local possible (final release) | Privacy Mode: no training, ZDR with providers (default-on for teams); with it off Cursor may train on code data; BYOK requests still route via Cursor | Runs locally; code goes to the provider you choose; can be fully local | By default data may be used for training; paid plans can opt out (then Zero Data Retention); Enterprise never trained on without consent; SOC 2 Type II | Google cloud; terms depend on sign-in method (Code Assist Standard/Enterprise, Gemini API, Vertex AI) | Microsoft cloud; enterprise gates; local BYOK possible in VS Code | Runs locally; code goes to the provider you choose; can be fully local | BYOK or Kilo-routed models; can be fully local | Free and individual (incl. paid social / Builder ID) users: content may be used for service improvement unless opted out; enterprise users (IAM Identity Center / IdP): not used; individual data stored in us-east-1 | — | MiniMax account or the provider you choose; can be fully local with BYOK | — | — | — | OpenAI cloud (ChatGPT or API terms), or fully local with `--oss` | You pick the provider; can be fully local | — | You pick the provider; can be fully local | Singapore operator; data stored in US, Singapore, Japan; LLM providers incl. Qwen and Kimi; training policy unverified | You pick the provider; can be fully local | — | — | Enterprise: Sourcegraph will not train on your company's data; LLM providers do not train on your codebase | — | — |
| **Best use case** | Open-source / local-first / git discipline (note: development has slowed) | Multi-model agent with remote orbs and shared team threads | Free Google terminal agent; former Gemini CLI free / Pro / Ultra users | Approval-gated agent beside your existing editor, on any model | Power users, big refactors, terminal-first workflows, CI integration | Architecture / planning sessions, visual debugging, MCP-extended workflows alongside any editor | Open-source agent inside your existing editor | Tencent Cloud / WeChat-ecosystem teams; CLI agent with custom model endpoints | Migrating off it, or forking the Apache-2.0 code | Polished IDE replacement, broad audience | DeepSeek users; plugin-built custom harnesses | Cursor alternative, especially alongside Devin cloud agents | Google Cloud / Code Assist teams; open-source Gemini terminal agent with very large context | Already on GitHub, want zero friction | Open-source local agent with a desktop UI and MCP extensions | One open-source agent across VS Code, JetBrains and terminal | AWS shops, spec-first teams, Amazon Q Developer migrations | — | MiniMax model users; MIT terminal agent with BYOK | — | — | — | ChatGPT subscribers; open-source terminal agent with a sandbox | Vendor-neutral open-source terminal agent; fully local setups | — | Minimal, hackable harness you extend yourself | Delegated long-running tasks; Qwen-ecosystem teams | Qwen-model users; open-source agent with local models | — | — | Enterprises on Sourcegraph with massive monorepos | — | — |

---

<!-- LIST:START -->
## Tools

### Aider <a name="aider"></a>

_AI pair programming in your terminal — edits code across your git repo with commit-per-change discipline._

<sub>★ 50.2k · v0.86.0 (2025-08-09)</sub>

**Site:** [https://aider.chat](https://aider.chat) · **Repo:** [https://github.com/Aider-AI/aider](https://github.com/Aider-AI/aider) · **License:** open-source · **Deployment:** cli

Aider is an open-source CLI coding assistant that edits code in an
existing git repository under the developer's direction. It's known for
two core design choices: it operates on git (every change becomes a
discrete commit with an auto-generated message, making rollback trivial),
and it builds a "repo map" of the codebase so the model always has
context for where functions and types live across files.

It supports any LLM provider — Anthropic Claude, OpenAI GPT, local models
via Ollama or OpenAI-compatible servers, DeepSeek, xAI. Unlike IDE-coupled
assistants, Aider lives in the terminal and plays well with any editor
the developer already uses.

The `/architect` mode separates planning (using a reasoning model) from
editing (using a fast edit model) for complex changes. The benchmark
leaderboard Aider maintains is a widely-cited reference for LLM coding
performance. Images (screenshots, mockups) and web pages can be added to
the chat for vision-capable models.

Staleness note (checked 2026-10-05): the latest tagged release is v0.86.0
from 2025-08-09, and the last commit to the main branch is from
2026-05-22. Aider still works and its docs are online, but development has
slowed sharply — weigh that before standardising on it.

**Features:**
- Git-first workflow with automatic commits per change
- Repo-map context for large codebase awareness
- Any LLM provider (Claude, GPT, local, DeepSeek, xAI)
- Architect mode: reasoning model plans, edit model executes
- Image and web-page input for vision-capable models
- Voice input support
- In-chat commands for file management, linting, testing
- Language-agnostic (Python, JS, Rust, Go, Java, C++, … )

**Best for:**
- Pair programming in the terminal without IDE lock-in
- Refactoring across multi-file changes with git discipline
- Adding features to existing codebases with reviewable commits
- Running local LLMs as coding assistants
- Developers who prefer vim / emacs over IDE-integrated assistants

---

### Amp <a name="amp"></a>

_Multi-model coding agent from Amp Inc. (spun out of Sourcegraph) — terminal CLI, web and Mac/iOS apps, with remote "orbs" that keep working after you close the laptop._

**Site:** [https://ampcode.com](https://ampcode.com) · **License:** commercial · **Deployment:** cli

Amp describes itself as "a coding agent and development environment built
for the frontier". It began inside Sourcegraph and became a separate
company on 2025-12-02 ("Amp is becoming a separate company. We're spinning
out of Sourcegraph"). It is closed source.

Amp chooses the models: its main agent runs frontier models (GPT-5.6,
Claude Fable 5.1 and fast models at the time of writing), with four modes
on "the Dial" (`low`, `medium`, `high`, `ultra`) and specialist subagents
(Search, Oracle, Librarian). Model Routing lets you send some or all models
through your own API keys, ChatGPT or other subscriptions, cloud platforms
(Bedrock, Google Cloud) or gateways (OpenRouter, Ollama Cloud, any
OpenAI/Anthropic-compatible URL).

The same threads run in the terminal CLI (`amp`; macOS, Linux, Windows via
WSL), on the web, and in the macOS / iOS apps. Work can run locally, on your
own "runners", or in "orbs" — remote machines Amp creates per thread. The
CLI connects to VS Code, Cursor, Windsurf, Zed and Neovim. It supports MCP,
plugins, skills and AGENTS.md, and images can be pasted or dragged into the
prompt.

Tiers are Hobby (free), Individual (Megawatt / Gigawatt), Teams and
Enterprise; usage beyond a tier is paid credits at provider API prices. The
former ad-supported "Amp Free" daily grant has been paused or reduced for
many users since 2026-05-23. Amp states that neither it nor its
subprocessors train on your data unless you opt in, and it is SOC 2 Type II.

**Features:**
- Terminal CLI `amp` (macOS, Linux, Windows via WSL); web; macOS and iOS apps
- Orbs (per-thread remote machines) and self-hosted runners
- Modes low / medium / high / ultra; Search, Oracle and Librarian subagents
- Model Routing — own keys, ChatGPT and other subscriptions, Bedrock / Google Cloud, OpenRouter and custom endpoints
- Editor connection for VS Code, Cursor, Windsurf, Zed, Neovim
- MCP, plugins, skills, AGENTS.md; TypeScript and Python SDKs
- Shared threads, multiplayer and workspaces for teams
- Plans — Hobby (free), Individual (Megawatt / Gigawatt), Teams, Enterprise

**Best for:**
- Developers who want the agent to pick frontier models per task
- Long-running tasks that continue on a remote machine
- Teams that share and review agent threads

---

### Antigravity CLI (Google Antigravity) <a name="antigravity-cli"></a>

_Google's `agy` terminal agent — part of Google Antigravity (desktop app, IDE, editor extensions on one harness) and the successor to Gemini CLI for free and Google AI Pro/Ultra users._

**Site:** [https://antigravity.google](https://antigravity.google) · **License:** commercial · **Deployment:** cli

Antigravity CLI (`agy`) is "the lightweight Terminal User Interface (TUI)
surface of Antigravity", built in Go. It shares one agent harness and one
set of settings with the rest of Google Antigravity: the Antigravity 2.0
desktop app, the Antigravity IDE, extensions for VS Code, Visual Studio,
JetBrains IDEs, Zed and Xcode, and a Python SDK. Conversations started in
the CLI can continue in Antigravity 2.0.

On 2026-06-18 Antigravity CLI replaced Gemini CLI for free and Google AI
Pro/Ultra users. It imports Gemini CLI extensions (as plugins), skills,
settings and MCP servers, and still reads `GEMINI.md` and `AGENTS.md`.

It runs natively on macOS, Linux and Windows. All individual accounts get
Gemini models with a weekly-limited quota; Google AI Pro and Ultra raise
the limits and allow AI-credit overages, and Ultra adds third-party models.
Teams use it under Google Cloud terms via Gemini Enterprise. There is no
bring-your-own-key for other providers, but the CLI can run on your own
Gemini API key. Individual-tier interactions may be used to improve Google
products (opt out in Settings). Closed source: the GitHub repo holds only
the README, changelog and examples.

**Features:**
- Terminal CLI `agy` (Go), native on macOS, Linux and Windows; headless `agy -p`
- Same harness as the Antigravity 2.0 desktop app and Antigravity IDE
- Extensions for VS Code, Visual Studio, JetBrains, Zed, Xcode
- Plans — free individual quota, Google AI Pro, Google AI Ultra; Gemini Enterprise for teams
- Gemini models (third-party models on Ultra); own Gemini API key supported in the CLI
- MCP, plugins, skills, hooks, subagents; imports Gemini CLI setups
- Image paste into the prompt

**Best for:**
- Former Gemini CLI free and Google AI Pro/Ultra users
- A no-cost Google terminal agent with a weekly quota
- Moving between terminal, desktop app and editor on one Google harness

---

### Atlarix <a name="atlarix"></a>

_Proprietary model-agnostic coding agent (desktop app, CLI, editor and Chrome extensions, PR reviewer) where every file edit is a diff you approve and shell commands run in a per-OS sandbox._

**Site:** [https://atlarix.dev](https://atlarix.dev) · **License:** freemium · **Deployment:** local

Atlarix, by NorahLabs, is a coding agent that works beside your editor rather
than replacing it. The same agent ships as a desktop app for macOS, Windows
and Linux, a terminal CLI (`atlarix`, which shares the app's sessions, keys
and MCP servers), an extension for VS Code, Cursor, Kiro, Windsurf and
VSCodium (Zed and JetBrains IDEs run it over the Agent Client Protocol), a
Chrome extension that drives your own browser, a GitHub pull-request reviewer
and a cloud agent that runs in GitHub Actions. It works in Explore, Plan,
Build, Debug and Review modes, and can split a task across parallel
sub-agents.

File edits come back as diffs you accept hunk by hunk. Ordinary shell
commands run on their own, inside a write-confining sandbox (Seatbelt on
macOS, Landlock on Linux, Low Integrity Level on Windows) that keeps writes
in your workspace, so a command can change project files without asking;
only commands flagged as dangerous wait for approval. Interactive terminal
tabs you drive yourself, the Chrome tools and computer use are outside that
sandbox, as its docs say. It builds no index or
embeddings; it searches the open folder with ripgrep when it needs to.

Models: Atlarix Auto (picks a model per step), the managed Atlarix Core
models, your own key for OpenAI, Anthropic, Google, DeepSeek, OpenRouter and
others, or a local model through Ollama or LM Studio. Your own keys and local
models are free. Free Auto, for accounts with no credit, sends prompts to
providers that may use them for training; the app asks before the first use.
Core models are paid through Pro or pay-as-you-go credit
([pricing](https://atlarix.dev/pricing)); the cloud agent (from Slack or
the web) runs on paid Atlarix models and uses your own GitHub Actions
minutes. Every surface, the CLI included, signs in to a free Atlarix
account. It is closed source. Installers and release notes are published in a public
[releases repo](https://github.com/AmariahAK/atlarix-releases). Product
analytics (PostHog) are opt-in.

**Features:**
- Desktop app (macOS, Windows, Linux), terminal CLI and editor extension sharing one agent
- File edits shown as diffs and approved hunk by hunk
- Shell commands run automatically in a per-OS write-confining sandbox; dangerous ones ask first
- Any model, including your own API key or a local model via Ollama or LM Studio
- Parallel sub-agents; Explore, Plan, Build, Debug and Review modes
- Chrome extension that tests your running app in your own browser
- GitHub pull-request reviewer and a GitHub Actions cloud agent
- MCP servers from the official MCP Registry

**Best for:**
- Developers who want an agent beside their existing editor, with approval on every file edit
- Working on local models or your own API keys without a subscription
- Teams that want the same agent on desktop, terminal, CI and PR review

---

### Claude Code <a name="claude-code"></a>

_Anthropic's terminal-first agentic coding assistant with deep tool use and codebase awareness._

**Site:** [https://claude.com/product/claude-code](https://claude.com/product/claude-code) · **License:** commercial · **Deployment:** cli

Claude Code is Anthropic's official agentic coding tool, available in the
terminal, IDEs (VS Code, JetBrains), the Claude desktop app, the browser
(cloud sessions at claude.ai/code) and the Claude iOS/Android app. It runs
only Claude models — via Anthropic directly or via Amazon Bedrock, Claude
Platform on AWS, Google Cloud's Agent Platform (formerly Vertex AI) or
Microsoft Foundry, optionally through an LLM gateway — and has first-class
tool use for reading
and editing files, running shell commands, searching codebases, browsing
the web, and orchestrating sub-agents. It ships with a hook system, slash
commands, MCP server support, and IDE integrations (VS Code, JetBrains).

Unlike chat-only coding assistants, Claude Code is agentic by design: it
plans, executes multi-step changes, reads its own output, and recovers
from errors. The Claude Agent SDK (Python and TypeScript) gives developers
the same tools, agent loop and context management that power Claude Code.
The public GitHub repo hosts the changelog, official plugins and the issue
tracker, not the source.

Privacy depends on how you sign in. With a Free, Pro or Max account,
Claude Code falls under Anthropic's Consumer Terms: data is used to train
future models when the account's model-improvement setting is on (5-year
retention; 30 days if off). Under the Commercial Terms (Team, Enterprise,
API and cloud platforms), Anthropic does not train on Claude Code prompts
or code and retains them for 30 days by default. Claude Code is included
in Pro, Max, Team and Enterprise (not Free), or billed through a Claude
Console/API account or a cloud provider.

Images can be dragged in, pasted (Ctrl+V; Alt+V on Windows/WSL) or
referenced by file path in a session.

Anthropic publishes both `llms.txt` and `llms-full.txt` for the Claude
Code documentation at code.claude.com, making it one of the best-indexed
coding-agent references available to other AI assistants.

**Features:**
- Terminal CLI with native tool use (Bash, Read, Edit, Write, Grep)
- Hook system for shaping agent behavior per-project
- Slash commands and user-defined skills via SKILL.md
- MCP server support for connecting external tools and data
- IDE integrations for VS Code and JetBrains; also in the desktop app, on the web (cloud sessions) and on iOS/Android
- Image input (drag-and-drop, paste or file path)
- Background task support and session persistence
- Claude Agent SDK exposes Claude Code's agent loop and tools for custom agents

**Best for:**
- Refactoring and migration across large codebases
- Debugging and fixing issues with full shell + git access
- Writing new features with reviewed commits and CI awareness
- Onboarding to unfamiliar repos via guided exploration
- Building and testing in one loop without leaving the terminal

---

### Claude Desktop <a name="claude-desktop"></a>

_Anthropic's desktop app (macOS, Windows, Linux beta) combining chat, Cowork agentic tasks and Claude Code, extensible via MCP, skills and plugins._

**Site:** [https://claude.com/download](https://claude.com/download) · **License:** commercial · **Deployment:** local

Claude Desktop is Anthropic's official native app for macOS, Windows,
and Linux (beta; Ubuntu 22.04+ / Debian 12+). While not exclusively a
coding tool, it combines: MCP (Model Context Protocol) servers that give
it filesystem, git, GitHub, database, and shell access; a skills system
for packaging repeatable coding workflows; the Code tab (Claude Code
inside Desktop) and Cowork for autonomous multi-step tasks; long-context
conversations synced to your Claude account; and Anthropic's current
Claude models (Fable 5.1, Opus 5.5, Sonnet 5.5, Haiku 4.5) running
underneath.

Compared to **Claude Code** (Anthropic's terminal CLI agent): same
underlying models and tool-use primitives, different interface. Claude
Desktop is faster for visual work (drop in screenshots, read PDFs,
inspect designs), and the chat-first UX suits multi-turn coding
sessions where you're thinking through architecture rather than
typing-to-edit. Claude Code wins for terminal-native workflows and
CI integration; Claude Desktop wins for the "I want to talk through
a problem with full repo access" mode.

Compared to **Cursor / Devin Desktop (formerly Windsurf)**: those are
IDE-bound. Claude Desktop is editor-agnostic — works alongside any editor
(VS Code, JetBrains, Neovim) by reading/writing files via MCP. In the
Code tab, Claude Code edits files directly, with a visual diff viewer,
integrated terminal and file editor.

Plus: Claude Desktop is the place where MCP server experimentation
happens. New community MCP servers ship constantly (puppeteer, Stripe,
Slack, Postgres, Sentry, ...) — adding any of them gives Claude
Desktop a new capability without changing the app.

**Features:**
- Native apps for macOS, Windows and Linux (beta; Ubuntu 22.04+ / Debian 12+)
- MCP (Model Context Protocol) integration — filesystem, git, GitHub, postgres, shell, browser, custom servers
- Skills system — package coding workflows as reusable invocations
- Code tab (Claude Code) and Cowork for autonomous multi-step tasks (Pro and above)
- Drop in screenshots / PDFs for visual debugging
- Long-context conversations synced to your Claude account
- Multiple models (Fable, Opus, Sonnet, Haiku) selectable; Fable on paid plans
- Editor-agnostic — pairs with any IDE you already use

**Best for:**
- Architecture / planning sessions where you talk through a design
- Multi-file refactors driven by chat with the agent reading the repo
- Visual debugging — drop in a screenshot of a broken UI
- Workflow automation via custom MCP servers and skills
- Power users who want Claude's full capabilities without committing to a CLI or new IDE
- Working alongside an existing editor (VS Code / JetBrains / Neovim) without replacing it

---

### Cline <a name="cline"></a>

_Apache-2.0 coding agent for VS Code-family editors and JetBrains, with a CLI and desktop app — bring your own keys or run local models._

<sub>★ 71.8k · v4.1.27 (2026-11-21)</sub>

**Site:** [https://cline.bot](https://cline.bot) · **Repo:** [https://github.com/cline/cline](https://github.com/cline/cline) · **License:** open-source · **Deployment:** local

Cline is "the open source coding agent in your IDE, terminal, & desktop",
licensed Apache 2.0. The extension installs into VS Code, Cursor,
Windsurf, VSCodium, Antigravity and JetBrains IDEs (JetBrains is listed
as an Enterprise feature on the pricing page); there is also a CLI
(interactive or headless for CI/CD), a desktop app (beta; macOS, Windows,
Linux) for open-weight models, Kanban (preview) and an SDK (`@cline/sdk`).

The open-source version is free and runs on your own API keys ("OpenAI,
Anthropic, Google, and others"), on Cline's usage-billing provider, or on
local models via Ollama and LM Studio. ClinePass is an optional
subscription for open models. An Enterprise tier adds team management,
SSO, audit logs and VPC deployment.

It supports MCP servers and plugins, and can scaffold new MCP tools on
request.

**Features:**
- Extension for VS Code, Cursor, Windsurf, VSCodium, Antigravity, JetBrains (listed as an Enterprise feature on the pricing page)
- CLI (interactive or headless) and desktop app (beta; macOS, Windows, Linux)
- Kanban (preview) and SDK (`@cline/sdk`)
- Bring your own API keys; local models via Ollama / LM Studio
- MCP servers and plugins
- Plans — Open Source (free) and Enterprise; optional ClinePass subscription for open models

**Best for:**
- Open-source agent inside an existing editor
- Teams that need BYOK with enterprise controls
- Local-model setups for code that can't leave the machine

---

### CodeBuddy (Tencent Cloud) <a name="codebuddy"></a>

_Tencent Cloud's AI coding assistant — CodeBuddy IDE, VS Code and JetBrains plugins, and the CodeBuddy Code terminal agent with MCP and custom (incl. local) models._

**Site:** [https://www.codebuddy.ai](https://www.codebuddy.ai) · **License:** commercial · **Deployment:** local

CodeBuddy is Tencent Cloud's coding assistant ("Tencent Cloud Code
Assistant"), with a China site at codebuddy.cn / copilot.tencent.com and an
international site at codebuddy.ai. It comes in three forms: CodeBuddy IDE
(Windows and macOS), plugins for VS Code and JetBrains IDEs, and CodeBuddy
Code, a terminal agent (`codebuddy` / `cbc`).

CodeBuddy Code installs via npm (`@tencent-ai/codebuddy-code`), Homebrew or
a native binary (beta) for macOS, Linux (x86_64 / arm64) and Windows. It
supports MCP, sub-agents, agent teams, skills, hooks, plugins, headless
mode, an HTTP API, an SDK (Python / TypeScript) and ACP for Zed. Custom
models can be added in `models.json` with any OpenAI-format endpoint,
including a local server such as Ollama, and images can be sent to
vision models.

Individual plans are Free and Pro, plus a Team plan; usage is metered in
credits. The CLI is distributed under a proprietary licence.

**Features:**
- CodeBuddy IDE (Windows, macOS); VS Code and JetBrains plugins
- CodeBuddy Code CLI (npm, Homebrew, native binary for macOS / Linux / Windows)
- MCP, sub-agents, agent teams, skills, hooks, plugins, SDK, ACP (Zed)
- Custom OpenAI-format models via models.json, including local endpoints
- Image input for vision models
- Plans — Free, Pro, Team

**Best for:**
- Teams in the Tencent Cloud / WeCom ecosystem
- A Claude Code-style terminal agent with custom or local model endpoints
- IDE plugin plus terminal agent from one vendor

---

### Continue (discontinued) <a name="continue-dev"></a>

_DISCONTINUED — Continue was acquired by Cursor in mid-2026; the Apache-2.0 repo is now read-only and no longer maintained._

<sub>★ 36.5k · v2.0.0-vscode (2026-06-19)</sub>

**Site:** [https://www.continue.dev](https://www.continue.dev) · **Repo:** [https://github.com/continuedev/continue](https://github.com/continuedev/continue) · **License:** open-source · **Deployment:** local

Continue was an open-source (Apache 2.0) coding agent for VS Code,
JetBrains and the terminal, best known for bring-your-own-model
configuration and first-class local LLM support (Ollama, LM Studio, vLLM).

It has been discontinued. continue.dev now reads "Continue was acquired by
Cursor", and the repository README states that it "is no longer actively
maintained and is read-only for all users". The team shipped final
releases (final published builds: VS Code extension 2.0.0 stable / 2.1.0
pre-release, tagged 2026-06-19; CLI 1.5.47 on npm, 2026-06-18; JetBrains
plugin 1.0.67). The source stays available under
Apache 2.0, so existing installs keep working and the code can be forked,
but there will be no fixes, new model support or security updates.

Kept on this list as a pointer for people searching for it. For an
actively maintained open-source, bring-your-own-model alternative, see
Cline, Kilo Code, OpenCode or Qwen Code.

Continue's `llms.txt` and `llms-full.txt` have returned 404 since at least
2026-07-24.

**Features:**
- Final releases: VS Code extension 2.0.0 (2026-06-19), CLI 1.5.47, JetBrains plugin 1.0.67
- Source remains Apache 2.0 on GitHub (read-only)
- No further maintenance

**Best for:**
- Existing users planning a migration
- Forks that want an Apache-2.0 IDE-agent codebase to build on

---

### Cursor <a name="cursor"></a>

_AI-first fork of VS Code with deep LLM integration, agent mode, and codebase-aware context._

**Site:** [https://cursor.com](https://cursor.com) · **License:** commercial · **Deployment:** local

Cursor is a commercial fork of VS Code that puts AI coding assistance at
the center of the editor rather than as an extension. It ships chat,
inline edits, multi-file rewrites, autocomplete, an agent mode for
autonomous task execution, and codebase-wide context retrieval out of the
box — running Cursor's own models (Composer 2.5, Grok 4.7) alongside
OpenAI, Anthropic and Google models.

Cursor differentiates on UX polish: @-mentions to reference files and
symbols, diff-style inline edits, a native command palette for AI
actions, and proprietary context-selection heuristics. Codebase search
uses a local Instant Grep index and an Explore subagent; Cursor "does not
store embeddings of your codebase for search". Its Agent (formerly
"Composer"; Composer is now Cursor's in-house model) can execute
multi-step refactors across many files with user approval gates.

It's closed-source and subscription-based. Plans are Hobby (free),
Individual (Pro / Pro+ / Ultra), Teams (Standard / Premium seats),
Enterprise, plus a Start plan (India only); paid plans include MCPs,
skills, hooks and cloud agents. A terminal agent, Cursor CLI (`agent`),
ships alongside the editor, together with an Agents Window, Cloud Agents
(web / iOS) and JetBrains support via ACP. Bring-your-own API keys
(OpenAI, Anthropic, Google, Azure, AWS Bedrock) work for chat models
only — per Cursor's docs, Tab completion stays on Cursor's built-in
models.

Ownership changed in 2026: "Cursor has officially been acquired by SpaceX"
(Cursor blog, 2026-08-14), completing a process that began with a SpaceXAI
model-training partnership in April. The product keeps its name. Cursor
also acquired Continue in mid-2026 (see that entry).

**Features:**
- VS Code fork with preserved extension compatibility
- Chat with @-file, @-symbol, @-web context references
- Inline edit with diff-preview before applying
- Agent mode for multi-step autonomous refactors
- Codebase search via a local Instant Grep index and an Explore subagent
- Tab autocomplete (runs on Cursor's built-in models)
- Cursor models (Composer, Grok) plus OpenAI, Anthropic and Google models
- Cursor CLI (`agent`) for terminal use
- Agents Window, Cloud Agents (web / iOS) and JetBrains via ACP
- MCP support

**Best for:**
- Professional developers who want maximum AI integration
- Teams that want a consistent IDE across members with built-in AI
- Large refactors that benefit from multi-file agent coordination
- Developers migrating from pure VS Code who want more AI than extensions provide

---

### DeepSeek Harness (dsh) <a name="deepseek-harness"></a>

_DeepSeek's MIT-licensed "everything is a plugin" agent harness — a coding agent out of the box, run as a local Web UI or desktop app, with DeepSeek, other providers or local models._

<sub>★ 285.6k · last push 2026-11-22</sub>

**Site:** [https://deepseek.com/harness](https://deepseek.com/harness) · **Repo:** [https://github.com/deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) · **License:** open-source · **Deployment:** local

DeepSeek Harness (`dsh`) is "an open-source agent harness developed by
DeepSeek AI", MIT-licensed and built on an everything-is-a-plugin
architecture powered by the Cordis plugin runtime: models, tools, skills,
sessions, sandboxes, the agent loop and the UI are all plugins you can
swap. It is in developer preview, and the README warns of
compatibility-breaking changes.

It runs as a local Web UI (`npx @deepseek-ai/dsh web`, needs Node.js) or as
a desktop app (macOS 13+ on Apple silicon, Windows 10+ x64). Models: a
DeepSeek API key, bundled third-party providers (e.g. Anthropic, OpenAI,
Moonshot/Kimi, Z.ai/GLM), or any custom OpenAI Chat Completions, OpenAI
Responses or Anthropic Messages endpoint; images can be enabled per model.
Ollama documents `ollama launch dsh` for local and Ollama Cloud models.

It connects MCP servers (stdio or Streamable HTTP), and its tool subsystems
include bash, PTY sessions, background jobs, LSP navigation, web access,
skills and workflows.

**Features:**
- Everything-is-a-plugin harness on Cordis; create plugins by conversation
- Local Web UI via npx; desktop app (macOS Apple silicon, Windows)
- DeepSeek, bundled third-party providers, custom OpenAI/Anthropic-format endpoints
- Local models via Ollama (`ollama launch dsh`)
- MCP (stdio, Streamable HTTP), LSP navigation, subagents, scheduled tasks
- MIT licence; developer preview

**Best for:**
- DeepSeek model users who want a first-party agent
- Building a custom agent harness from swappable plugins
- Local-model agent work through Ollama

---

### Devin Desktop (formerly Windsurf) <a name="devin-desktop"></a>

_Cognition's AI-native IDE — the product formerly called Windsurf (and before that, Codeium), now built around the Devin Local agent._

**Site:** [https://devin.ai/desktop](https://devin.ai/desktop) · **License:** commercial · **Deployment:** local

Devin Desktop is the product that used to be called Windsurf. Cognition
(the company behind the Devin cloud agent) acquired Windsurf's "IP,
product, trademark and brand" on 2025-07-14, after Google hired Windsurf's
CEO and licensed its technology. On 2026-06-02 Windsurf was renamed Devin
Desktop via an over-the-air update: same editor, settings and extensions,
and — per Cognition — the same plans. windsurf.com and codeium.com now
redirect to devin.ai/desktop.

The rename also replaced the agent. Cascade, Windsurf's original agent,
was succeeded by Devin Local, rewritten from scratch in Rust; the legacy
Cascade agent remained available through July 2026. Devin Local shares
its agent harness with Devin CLI, Cognition's terminal agent (macOS,
Linux, WSL, Windows), which can hand tasks off to Devin Cloud. The editor
now positions itself as a command center for local and cloud agents
(including Devin itself) and speaks the Agent Client Protocol (ACP).

The old Codeium autocomplete extensions live on as "Windsurf plugins", but
Cognition's docs put the VS Code, Vim/Neovim, Visual Studio, Jupyter,
Chrome and Eclipse plugins in maintenance mode, and say of the JetBrains
plugin that "Cascade is being deprecated"; for JetBrains the FAQ now
recommends Devin over ACP. This list no longer carries a separate Codeium
entry.

**Features:**
- VS Code-based IDE (backwards-compatible with Windsurf and VS Code extensions)
- Devin Local agent (replaced Cascade in June–July 2026)
- Devin CLI — the same agent harness in the terminal (macOS, Linux, WSL, Windows)
- Agent Command Center for managing local and cloud agents
- MCP server integration
- RAG-based codebase indexing and Fast Context retrieval
- Model menu (SWE-2, Claude, GPT, Gemini, Grok) with the Adaptive router
- Plans — Free, Pro, Max, Teams, Enterprise

**Best for:**
- Developers who want a Cursor-style AI IDE from a different vendor
- Teams that also use Devin cloud agents and want one place to manage both
- Former Windsurf / Codeium users (the update carried settings forward)

---

### Gemini CLI <a name="gemini-cli"></a>

_Google's open-source (Apache 2.0) terminal agent for Gemini models — now for Code Assist Standard/Enterprise, Google Cloud and paid Gemini API key users; free and Google AI Pro/Ultra users moved to Antigravity CLI on 2026-06-18, and Google says it isn't optimized for Gemini 4 and points to Antigravity CLI for the latest models._

<sub>★ 109k · v0.70.0 (2026-11-19)</sub>

**Site:** [https://geminicli.com](https://geminicli.com) · **Repo:** [https://github.com/google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) · **License:** open-source · **Deployment:** cli

Gemini CLI is "an open-source AI agent that brings the power of Gemini
directly into your terminal", licensed Apache 2.0. It runs Gemini 3
models with a 1M-token context window and can build from PDFs, images or
sketches using Gemini's multimodal input.

Since 2026-06-18 Gemini CLI no longer serves free (Gemini Code Assist for
individuals) or Google AI Pro/Ultra sign-ins — Google moved those users to
Antigravity CLI. It remains supported for organisations with a Gemini
Code Assist Standard or Enterprise licence, through Google Cloud / Vertex
AI, and with paid Gemini API keys. Which privacy terms apply depends on
that sign-in method (Code Assist, Gemini API or Google Cloud).

It supports MCP servers and extensions. Editor integration is via the
Gemini CLI Companion extension for VS Code-compatible IDEs, and via the
Agent Client Protocol for JetBrains IDEs, Zed and other ACP editors.

**Features:**
- Terminal agent, Apache 2.0
- Code Assist Standard/Enterprise licence, Vertex AI or paid Gemini API key (free and Google AI Pro/Ultra sign-in ended 2026-06-18)
- Gemini 3 models, 1M-token context
- Multimodal input (images, PDFs, sketches)
- MCP servers and extensions
- VS Code companion extension; ACP for JetBrains and Zed

**Best for:**
- Teams on Gemini Code Assist Standard/Enterprise or Google Cloud who want an open-source, auditable terminal agent
- Google Cloud / Vertex AI shops
- Very large context tasks (whole-repo reading)

---

### GitHub Copilot <a name="github-copilot"></a>

_GitHub's native AI coding assistant with chat, autocomplete, and agent mode across major IDEs._

**Site:** [https://github.com/features/copilot](https://github.com/features/copilot) · **License:** commercial · **Deployment:** local

GitHub Copilot is the original and most widely deployed AI coding
assistant, integrated natively into VS Code, Visual Studio, JetBrains
IDEs, Eclipse, Xcode, Neovim, and GitHub itself. It offers inline code
completion, chat, a multi-file agent mode, pull-request summaries, and a
terminal agent, GitHub Copilot CLI (`copilot`), which ships with the
GitHub MCP server preconfigured and accepts additional MCP servers. The
older `gh copilot` extension was deprecated on 2025-10-25 in favour of
Copilot CLI. Copilot CLI runs on Linux, macOS and Windows (PowerShell and
WSL), accepts image and PDF attachments, and supports BYOK including
local models (OpenAI-compatible endpoints, Ollama, vLLM, Foundry Local,
Azure OpenAI, Anthropic). The GitHub Copilot app, a desktop app built on
Copilot CLI for macOS, Linux and Windows, runs parallel agent sessions
and is available in all plans.

Under the hood Copilot routes to multiple LLMs — GPT, Claude Sonnet,
Gemini — with model choice exposed to users on the paid tiers. In VS Code,
Bring Your Own Key (BYOK) connects any compatible model provider, including
local models via the Ollama extension; per the VS Code docs, "You can use a
local model completely offline", and BYOK models work without a Copilot
plan or GitHub sign-in (Business/Enterprise admins can disable BYOK). Its
reach within the GitHub platform (issues, PRs, code review, Actions)
makes it a practical default for teams already on GitHub.

For enterprise deployments, Copilot offers SOC 2 compliance, data
residency, code reference filtering, and the ability to restrict
external traffic.

**Features:**
- VS Code, Visual Studio, JetBrains, Eclipse, Xcode, Neovim integrations
- Inline autocomplete, chat, and multi-file agent mode
- Pull-request and code-review assistance on GitHub
- Multiple model backends (GPT, Claude, Gemini)
- GitHub Copilot CLI (`copilot`) — terminal agent with MCP, BYOK and local models via Ollama (replaced `gh copilot`)
- GitHub Copilot app — desktop app for parallel agent sessions, built on Copilot CLI (macOS, Linux, Windows)
- BYOK and offline local models in VS Code (Ollama extension)
- Enterprise tier with SOC 2, data residency, content filtering
- Plans — Free, Student, Pro, Pro+, Max, Business, Enterprise (free Copilot Pro for eligible teachers and popular-OSS maintainers)

**Best for:**
- Professional development at organizations already on GitHub
- Teams needing enterprise compliance posture out of the box
- Users who want PR / issue / code-review AI integrated into Git workflow
- Cross-IDE consistency (one subscription, many editors)
- Students and OSS maintainers on the free tier

---

### goose <a name="goose"></a>

_Apache-2.0 local AI agent (desktop app, CLI and API) started by Block and now part of the Linux Foundation's Agentic AI Foundation — 15+ providers, local models and MCP extensions._

<sub>★ 56.9k · v1.60.2 (2026-11-20)</sub>

**Site:** [https://goose-docs.ai](https://goose-docs.ai) · **Repo:** [https://github.com/aaif-goose/goose](https://github.com/aaif-goose/goose) · **License:** open-source · **Deployment:** local

goose is "your native open source AI agent — desktop app, CLI, and API —
for code, workflows, and everything in between", written in Rust and
licensed Apache 2.0. Block created it; it is now "part of the Agentic AI
Foundation (AAIF) at the Linux Foundation", and the repository moved from
`block/goose` to `aaif-goose/goose` (the old URL redirects). The docs moved
from block.github.io/goose to goose-docs.ai.

It runs on your machine, with a native desktop app and a CLI for macOS,
Linux and Windows (native Windows install via Git Bash or PowerShell; WSL
optional). It works with "15+ providers — Anthropic, OpenAI, Google,
Ollama, OpenRouter, Azure, Bedrock, and more", can use existing Claude,
ChatGPT or Gemini subscriptions via ACP, and runs local models through
Ollama, LM Studio, Docker Model Runner, Ramalama and other
OpenAI-compatible servers.

Capabilities come from MCP extensions (70+), reusable recipes, subagents
and project hints (`.goosehints` / AGENTS.md).

**Features:**
- Desktop app and CLI for macOS, Linux and Windows; embeddable API
- 15+ providers; subscriptions via ACP; local models via Ollama, LM Studio, Docker Model Runner, Ramalama
- MCP extensions (70+), built-in Developer extension for shell and file editing
- Recipes (shareable task templates), sessions, `.goosehints` / AGENTS.md
- Apache 2.0, governed under the Agentic AI Foundation (Linux Foundation)

**Best for:**
- Open-source, vendor-neutral agent with a desktop UI as well as a CLI
- Fully local agent work with open-weight models
- Automations shared as recipes across a team

---

### Kilo Code <a name="kilo-code"></a>

_MIT-licensed coding agent for VS Code, JetBrains and the CLI with 500+ models, BYOK and local models._

<sub>★ 28.1k · v7.8.32 (2026-11-20)</sub>

**Site:** [https://kilo.ai](https://kilo.ai) · **Repo:** [https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode) · **License:** open-source · **Deployment:** local

Kilo Code is an MIT-licensed coding agent that "meets you everywhere you
work": VS Code, JetBrains, the CLI, and a cloud surface at app.kilo.ai.
The Kilo CLI is a fork of OpenCode.

Kilo's pricing page lists a free and open-source tier (VS Code, JetBrains
and CLI extensions), plus Teams and Enterprise (14-day Enterprise
trial). You can "Bring your own Anthropic, OpenAI, Google, Azure, AWS
Bedrock, or other provider keys" and "Run local models with Ollama or
LM Studio"; through a Kilo account (Kilo Gateway, or the optional Kilo
Pass) there are 500+ models with mid-task switching. Opt-in Codebase
Indexing adds semantic search with embeddings.

A Kilo Marketplace distributes agents, skills, MCP servers and plugins.

Kilo's `llms.txt` is served, but as of 2026-10-05 its page links point
at `kilocode-docs.vercel.app` raw-markdown URLs that return 404, so it is
of limited use to agents.

**Features:**
- VS Code and JetBrains extensions, CLI (OpenCode fork), cloud agents
- 500+ models; BYOK for major providers
- Local models via Ollama or LM Studio
- Opt-in Codebase Indexing (semantic search)
- Marketplace for agents, skills, MCP servers, plugins
- Plans — Free & Open Source, Teams, Enterprise; optional Kilo Pass for inference

**Best for:**
- One open-source agent across VS Code, JetBrains and terminal
- Teams that want BYOK and model choice with central billing
- Local-model workflows

---

### Kiro (successor to Amazon Q Developer) <a name="kiro"></a>

_AWS's spec-driven coding agent (IDE, CLI, web) — the replacement for Amazon Q Developer, whose IDE plugins reach end of support on 2027-04-30._

**Site:** [https://kiro.dev](https://kiro.dev) · **License:** commercial · **Deployment:** local

Kiro is AWS's AI coding agent, built around one agent harness shared by
the Kiro IDE, the Kiro CLI, a web surface, iOS (TestFlight early access),
Kiro Crew (a multi-agent personal agent for macOS, Linux and Windows)
and any ACP-compatible editor. Its distinguishing idea is
spec-driven development: a feature is
planned as requirements, design and tasks before the agent implements it,
with steering files and event-driven hooks shaping the agent's behaviour.

Kiro is what AWS points Amazon Q Developer users to. Per AWS's end-of-support
announcement, new Q Developer Free Tier accounts and subscriptions were
blocked from 2026-05-15, and "Amazon Q Developer IDE plugins and paid
Subscriptions will reach end of support on April 30, 2027, giving customers
12 months to transition to Kiro." The Q Developer CLI has already become
Kiro CLI — Kiro's docs call it "the next update of the Q CLI", with
existing workflows, subscription and authentication carried over. Kiro
CLI runs on macOS, Linux and Windows 11 (PowerShell).

Models come from several providers (Anthropic, OpenAI and open-weight
families such as DeepSeek, GLM, MiniMax and Qwen). The docs we checked do
not describe bring-your-own-key or local-model support. The public GitHub
repository (kirodotdev/Kiro) is an issue and feedback tracker; the
product source is not hosted there.

**Features:**
- Spec-driven development (requirements → design → tasks)
- Steering files and event-driven agent hooks
- MCP support
- Kiro IDE, Kiro CLI (successor to Amazon Q Developer CLI), web, iOS and Kiro Crew
- ACP support for other editors
- Multi-provider model menu (Anthropic, OpenAI, open-weight models)
- Plans — Free, Pro, Pro+, Pro Max, Power, Enterprise

**Best for:**
- Amazon Q Developer users migrating before the 2027-04-30 end of support
- Teams that want a written spec before the agent touches code
- AWS-centric organisations standardising on an AWS-supported agent

---

### Mel – the agentic terminal <a name="mel"></a>

_A terminal for macOS, Windows and Linux with a team of AI coding agents and configurable approvals, plus a VS Code extension._

**Site:** [https://www.openmel.dev](https://www.openmel.dev) · **License:** freemium · **Deployment:** local

Mel is a terminal for macOS, Windows and Linux with a team of AI coding
agents: you describe the work and the agents plan it, write the code, test
it and get it ready to ship, while you watch each step in the terminal.
Approvals are configurable, so you choose which edits and commands run on
their own and which wait for your OK. A VS Code extension brings the same
agents into the editor.

The terminal is a free download with no account needed, and the agent is
free on your own provider key. Paid Pro, Max and Business plans add Mel's
hosted-AI credits ([pricing](https://www.openmel.dev/pricing)). Mel is
proprietary (Thinkverse AI LLC).

**Features:**
- Terminal for macOS, Windows and Linux with a built-in team of AI coding agents
- Agents plan, write, test and get code ready to ship
- Configurable approvals for edits and commands
- VS Code extension with the same agent team
- Free terminal, and the agent free on your own provider key

---

### MiniMax Code <a name="minimax-code"></a>

_MiniMax's coding agent — an MIT-licensed terminal CLI (`mcode`) plus a desktop app, running MiniMax models on an M Plan or any compatible model you bring._

<sub>★ 2.3k · v0.7.2 (2026-10-31)</sub>

**Site:** [https://agent.minimax.io/docs/cli/quick-start](https://agent.minimax.io/docs/cli/quick-start) · **Repo:** [https://github.com/MiniMax-AI/minimax-code](https://github.com/MiniMax-AI/minimax-code) · **License:** open-source · **Deployment:** cli

MiniMax Code is MiniMax's agent product: a desktop app (macOS, Windows)
for software development and other tasks, and MiniMax Code CLI, a terminal
agent run as `mcode`. The CLI source — terminal TUI, headless CLI and ACP
components — is open on GitHub under MIT for first-party code; the desktop
app is distributed separately. The repo's licence notes say some terminal
code derives from Pi and keeps its original licence declarations.

The CLI installs with a one-line script on macOS, Linux and WSL, a
PowerShell script on Windows, or npm (`@minimax-ai/code`). You either sign
in with a MiniMax account (mainland China or Global region) or bring your
own key — "BYOK does not require a MiniMax login" — by adding any provider
with a base URL, API format and model name, including custom/local models.
It offers interactive, headless (`mcode exec`) and ACP modes, with skills,
MCP and plugins.

MiniMax's subscription is M Plan (tiers Go, Explore, Build; built on the
earlier Token Plan), which also works in other tools such as Claude Code,
Codex, Cursor and OpenCode.

**Features:**
- Terminal CLI `mcode` (macOS, Linux, WSL, Windows); MIT first-party source
- Desktop app for macOS and Windows (closed, separate)
- MiniMax account sign-in or BYOK with any compatible endpoint, incl. local models
- Interactive TUI, headless `mcode exec` for CI, ACP for editors
- Skills, MCP, plugins
- Plans — M Plan (Go, Explore, Build) / Token Plan

**Best for:**
- MiniMax M-series model users who want a first-party agent
- An MIT-licensed terminal agent that also runs other providers or local models
- Scripted / CI runs with structured output

---

### Mixdog <a name="mixdog"></a>

_Open-source (Apache-2.0) desktop and terminal coding agent where a lead model plans and cheaper models search, edit and review, assigned by role._

<sub>★ 259 · v1.4.5 (2026-11-03)</sub>

**Site:** [https://mixdog.ai](https://mixdog.ai) · **Repo:** [https://github.com/tribgames/mixdog](https://github.com/tribgames/mixdog) · **License:** open-source · **Deployment:** local

Mixdog is an open-source (Apache-2.0) coding agent with a desktop app for
Windows, macOS and Linux, also runnable in the terminal (`npm install -g
mixdog`, Node.js 22.19+ or 24+). A strong lead model plans the work while
cheaper models search, edit and review in parallel; each role can use a
different model, with fallback models for usage limits. A small local model
picks the reasoning effort for each step (on by default).

It signs in with an existing Claude, ChatGPT, Grok or Muse Code account,
takes API keys (Anthropic, OpenAI, Gemini, xAI, OpenRouter, DeepSeek and
others), or runs local models (the built-in local provider needs Windows
x64 with an NVIDIA GPU). The README itself warns that the Cursor,
Antigravity and MiMo sign-ins, off by default, risk account restrictions.

Its "fewer tokens" claim rests on Terminal-Bench 2.1 runs against Codex CLI
and Claude Code on the same models, with verdicts, logs and scripts
published under benchmarks/terminal-bench-2.1/ in the repository; the
reference run against Codex CLI uses five trials per task, the other runs
are single passes. It is a young project (first npm release June 2026), funded through
its maintainer's GitHub Sponsors.

**Features:**
- Lead model plus cheaper models for search, edit and review, assigned by role
- Sign in with Claude, ChatGPT, Grok or Muse Code accounts, API keys, or local models
- Built-in editor, terminals, Git and GitHub integration, code graph and language servers
- Goals, schedules and webhooks for unattended work
- Headless `mixdog exec` for single non-interactive runs
- Browser and desktop control, Office and PDF documents

**Best for:**
- Coding with an existing AI subscription instead of separate API billing
- Splitting planning and routine edits across models to reduce token use

---

### Octuo <a name="octuo"></a>

_Paid assistant (macOS, web, iPhone/iPad) that hands coding work to Claude Code, Codex and MCP tools under your own accounts, tracks each run and brings the results back._

**Site:** [https://www.tutuo.ai/en/octuo/](https://www.tutuo.ai/en/octuo/) · **License:** commercial · **Deployment:** saas

Octuo, by Tutuo, Inc., is not a coding agent itself: it is an assistant that
puts other AI tools to work. Tell it what you want done and it prepares
supported tools where it can (it can install and configure coding CLIs),
briefs agents such as Claude Code and Codex with the context each task
needs, hands work to MCP tools, tracks every run and brings the results back
into one conversation. Long, multi-step tasks, schedules and condition
watches keep running, and anything that needs your decision waits in an
Attention list.

It runs as a Mac app (macOS 15+, signed and notarized), in the browser, and
on iPhone/iPad (iOS 18+); a Mac is needed only to use the tools and apps on
your Mac. Most model calls go to cloud-hosted models. Memory is visible and
editable, and passwords and API keys sit in an encrypted Secrets Vault, so
the model never sees raw credentials, with each use written to an audit log.
Claude Code and Codex run under your own accounts and are billed by their
providers, separately from Octuo.

Octuo is a paid, credit-based product with a one-time trial allowance and no
card needed to start ([pricing](https://www.tutuo.ai/en/octuo/)). It is
closed source; there is no public repository.

**Features:**
- Delegates work to Claude Code, Codex and MCP tools, and installs and configures supported coding CLIs
- Tracks every run and brings results back into one conversation
- Long tasks, schedules and condition watches, with decisions collected in an Attention list
- Canvas views (checklists, trackers, dashboards) inside the assistant
- Visible, editable memory; an encrypted Secrets Vault with an audit log
- Mac app, web app and iPhone/iPad app on one account

**Best for:**
- Coordinating multi-part coding jobs across Claude Code, Codex and MCP tools from one place
- Keeping long-running agent work going and answering its decisions from a phone
- Using agents without handing raw credentials to the model

---

### Open Interpreter <a name="open-interpreter"></a>

_Apache-2.0 terminal coding agent forked from OpenAI's Codex, aimed at low-cost and open-weight models, with switchable harness emulation._

<sub>★ 68.9k · rust-v0.0.61 (2026-11-11)</sub>

**Site:** [https://www.openinterpreter.com](https://www.openinterpreter.com) · **Repo:** [https://github.com/openinterpreter/openinterpreter](https://github.com/openinterpreter/openinterpreter) · **License:** open-source · **Deployment:** cli

Open Interpreter is now "a coding agent optimized for low-cost models",
licensed Apache 2.0. The current version is written in Rust and is a fork
of OpenAI's Codex; the original Python project of the same name lives on
as a community-maintained fork at `endolith/open-interpreter`. It installs
with a script on macOS, Linux and Windows and starts with `i` or
`interpreter`.

Its distinguishing feature is harness emulation: `/harness` switches
between Rust re-implementations of other agents' harnesses (Claude Code,
Kimi Code, Kimi CLI, Qwen Code, ZCode, DeepSeek TUI, SWE-agent and
others), so a model can run in the harness its provider recommends.

Models: OpenAI (ChatGPT sign-in or API key), Amazon Bedrock, a generated
catalogue of hosted providers (Anthropic, OpenRouter, Groq, DeepSeek,
Moonshot/Kimi, Z.AI and more), custom providers, and local models through
Ollama and LM Studio. It runs commands inside native sandboxing, supports
MCP, skills, hooks, `AGENTS.md` and `.agents/skills`, runs as an ACP agent
for editors (`interpreter acp`), and speaks the Codex exec protocol, so
the Codex SDK can drive it.

**Features:**
- Terminal agent (Rust, Codex fork), Apache 2.0; macOS, Linux, Windows
- Harness emulation via `/harness` (Claude Code, Kimi Code, Qwen Code, DeepSeek TUI, SWE-agent and others)
- ChatGPT sign-in, API keys for many hosted providers, custom providers
- Local models via Ollama and LM Studio
- Native sandboxing on macOS, Linux and Windows
- MCP, skills, hooks, `AGENTS.md`; ACP mode for editors; Codex SDK compatible
- Built-in QA skill for testing web and native apps

**Best for:**
- Running open-weight or low-cost models in the harness they were tuned for
- Teams already on the Codex SDK who want to swap in other models
- An Apache-2.0 terminal agent that also works with local models

---

### OpenAI Codex CLI <a name="codex-cli"></a>

_OpenAI's open-source (Apache 2.0) coding agent that runs locally in your terminal, with IDE extensions and the ChatGPT desktop app on the same harness._

<sub>★ 136.1k · rust-v0.171.0 (2026-11-20)</sub>

**Site:** [https://learn.chatgpt.com/docs/codex/cli](https://learn.chatgpt.com/docs/codex/cli) · **Repo:** [https://github.com/openai/codex](https://github.com/openai/codex) · **License:** open-source · **Deployment:** cli

Codex CLI is "a coding agent from OpenAI that runs locally on your
computer". The CLI is open source under Apache 2.0 and written in Rust;
the same agent is available as an IDE extension (VS Code, Cursor,
Windsurf, VS Code Insiders, with Xcode and JetBrains providing their own
integrations), inside the ChatGPT desktop app (macOS, Windows; Linux in
preview; `codex app` opens it) and as a cloud agent (Codex Cloud) at
chatgpt.com/codex.

You can sign in with a ChatGPT account — Codex in the CLI and IDE
extension is included in the Plus, Pro, Business, Edu and Enterprise
plans (Free and Go include Codex only in the ChatGPT desktop app) — or
use an API key, which OpenAI recommends for CI and shared environments.
It is not locked to OpenAI's hosted models: with `--oss` it runs against a
local "open source" provider such as Ollama or LM Studio, and custom
model providers can be defined in `config.toml`.

It supports MCP servers, lifecycle hooks, skills, AGENTS.md project
instructions and a configurable sandbox, and accepts image attachments
(`--image`).

**Features:**
- Terminal agent (Rust), Apache 2.0
- Sign in with ChatGPT (Plus through Enterprise) or an API key
- Local models via `--oss` (Ollama, LM Studio) and custom providers
- MCP servers, hooks, skills, AGENTS.md
- Image attachments (`--image`)
- IDE extension for VS Code-family editors; ChatGPT desktop app; Codex Cloud

**Best for:**
- ChatGPT subscribers who want a terminal agent included in their plan
- Open-source, auditable CLI agent with a sandbox
- Mixing hosted OpenAI models with local open-weight models

---

### OpenCode <a name="opencode"></a>

_MIT-licensed, provider-agnostic coding agent for the terminal, with a desktop app and a web UI; OpenCode 2 is now the default install._

<sub>★ 228.6k · v1.19.6 (2026-11-17)</sub>

**Site:** [https://opencode.ai](https://opencode.ai) · **Repo:** [https://github.com/anomalyco/opencode](https://github.com/anomalyco/opencode) · **License:** open-source · **Deployment:** cli

OpenCode describes itself as "the open source AI coding agent". It is
MIT-licensed (about 213k GitHub stars as of 2026-10-13); the
repository moved from `sst/opencode` to `anomalyco/opencode`, and the
project is maintained by Anomaly.

OpenCode 2 (first release 2.0.0 on 2026-09-11) is now what the website
and the README's npm line install: `curl -fsSL https://opencode.ai/v2/install | bash`
or `npm install -g @opencode/cli`. OpenCode 1 is still published as the
`opencode-ai` npm package (1.19.5, 2026-10-28) with its own docs; 1.19
adds `opencode upgrade --major` to move to 2, and since 1.19.2 a 1.x
install is never offered a 2.x build as a regular update. Both versions use the
`opencode` command and are not installed side by side by default. The
migration guide lists three intentional breaking changes: a new plugin
API (V1 plugins do not run in V2), new server API and client contracts,
and terminal settings moving from `tui.json` to one global `cli.json`
(migrated automatically). V1 configuration is still read; a native V2
config format is optional. V2 accepts but no longer runs LSP servers, so
it produces no language-server diagnostics.

It is provider-agnostic: providers and models come from the models.dev
catalog, custom OpenAI-compatible providers can be added, and Ollama,
LM Studio and vLLM are discovered locally. GitHub Copilot connects
through device sign-in and ChatGPT sign-in is supported. Optional paid
offerings are the OpenCode Console (pay-as-you-go access to models tested
by the OpenCode team, team workspaces and policies) and OpenCode Go /
Go Plus subscriptions for open models. Built-in agents are `build`
(default), `plan` (explores and plans without editing project files) and
a `general` subagent; custom agents are Markdown or JSON files.

Besides the terminal UI there is a desktop app (macOS, Windows, Linux)
and a password-protected web UI started with `opencode pair`.
`opencode acp` runs it as an Agent Client Protocol agent for clients
such as Zed; the V2 docs have no IDE extension page. It supports MCP
servers, skills, plugins and image attachments.

**Features:**
- Terminal agent, MIT licence; V2 via `npm install -g @opencode/cli`
- Providers from the models.dev catalog plus custom ones; local discovery for Ollama, LM Studio, vLLM
- Sign in with GitHub Copilot or ChatGPT
- Built-in `build` and `plan` agents, `general` subagent, custom agents
- MCP servers, skills, plugins (new plugin API in V2)
- Image attachments (PNG, JPEG, GIF, WebP) for models with image input
- Desktop app (macOS, Windows, Linux) and web UI (`opencode pair`)
- ACP agent mode (`opencode acp`) for ACP clients such as Zed

**Best for:**
- Open-source, vendor-neutral terminal agent
- Running fully local with open-weight models
- Switching providers without switching tools

---

### Orbi <a name="orbi"></a>

_GitHub delivery workflow with separate implementation and review sessions, CI-gated merges and separately requested releases._

<sub>★ 260 · v0.7.61 (2026-11-22)</sub>

**Site:** [https://orbi.build/](https://orbi.build/) · **Repo:** [https://github.com/orbi-build/orbi](https://github.com/orbi-build/orbi) · **License:** open-source · **Deployment:** self-hosted

Orbi is a GitHub App in Cloud and an open-source engine you can self-host.
Label an issue ai-ready, and an AI agent implements the change in a Git
worktree. Orbi pushes a branch and opens a PR. A separate review session
fixes findings and reruns tests, and Orbi merges after CI passes. A separate
Release task updates the version, creates a tag and publishes a GitHub Release.

Self-hosting requires Python, GitHub authentication and a working model
provider through Pi. Local OpenAI-compatible endpoints are supported.
The source is available under AGPL-3.0 or the Sustainable Use License.
Orbi Cloud runs the same delivery line on Orbi's infrastructure, with your
Issues, PRs and releases staying in your repositories
([Orbi Cloud](https://orbi.build/cloud/)).

**Features:**
- Implements labelled GitHub issues in separate Git worktrees
- Opens pull requests for the implemented changes
- Uses a separate review session to fix findings and rerun tests
- Merges after review and CI pass
- Handles versioning, tags and GitHub Releases through separate release tasks
- Supports local OpenAI-compatible model endpoints when self-hosted

**Best for:**
- Delivering GitHub issues through implementation, review and merge
- Running implementation and review with a self-hosted model provider
- Requesting releases after changes have been merged

---

### Pi <a name="pi"></a>

_MIT-licensed minimal agent harness for the terminal (Earendil) — 15+ providers, local models, and everything else built as extensions; 1.0 shipped 2026-10-01._

<sub>★ 123.3k · v1.6.0 (2026-11-20)</sub>

**Site:** [https://pi.dev](https://pi.dev) · **Repo:** [https://github.com/earendil-works/pi](https://github.com/earendil-works/pi) · **License:** open-source · **Deployment:** cli

Pi is "a minimal agent harness. Adapt Pi to your workflows, not the other
way around." Started by Mario Zechner and now developed by Earendil Inc.
and contributors under the MIT licence, it reached 1.0 on 2026-10-01. The
repository moved from `badlogic/pi-mono` to `earendil-works/pi` (redirects).

It deliberately ships a small core — no built-in sub-agents, plan mode,
permission popups or to-dos — and you add features as TypeScript
extensions, skills, prompt templates and themes, bundled as Pi packages
installable from npm or git. Pi 1.0 added built-in MCP with "Codemode",
reversing Pi's earlier no-MCP stance.

It supports "15+ providers, hundreds of models" (Anthropic, OpenAI, Google,
Azure, Bedrock, Mistral, Groq, xAI, OpenRouter, Ollama and more), signing in
with API keys or subscriptions via `/login`, plus local GGUF models through
the llama.cpp router and Ollama / LM Studio / vLLM via `models.json`.
Sessions are trees you can branch, export to HTML or share. Modes:
interactive TUI, print/JSON, RPC and an SDK. It installs on macOS, Linux and
Windows (PowerShell installer).

**Features:**
- Terminal agent, MIT; install via script (macOS / Linux / Windows) or npm
- 15+ providers; API keys or subscriptions; local models via llama.cpp, Ollama, LM Studio, vLLM
- Extensions, skills, prompt templates, themes, shareable Pi packages
- Built-in MCP with Codemode (since 1.0)
- Branchable session trees, HTML export and sharing
- Interactive, print/JSON, RPC and SDK modes
- Image paste or drag-in

**Best for:**
- Developers who want a small harness they shape themselves
- Embedding an agent loop in other apps (SDK / RPC)
- Switching providers and models mid-session, including local models

---

### Qoder (incl. Qoder CLI) <a name="qoder"></a>

_Alibaba's agentic coding platform — Qoder IDE, a JetBrains plugin and the Qoder CLI terminal agent, with Quest mode, Repo Wiki and bring-your-own-key models._

**Site:** [https://qoder.com](https://qoder.com) · **License:** commercial · **Deployment:** local

Qoder is an agentic coding platform launched by Alibaba in August 2025 and
operated by BRIGHT ZENITH PRIVATE LIMITED (Singapore). The product family
covers the Qoder IDE (Windows and macOS install guides), a JetBrains plugin,
the Qoder CLI, Cloud Agents and QoderWork.

Qoder CLI is "a command-line AI Coding Assistant under the Qoder brand". It
installs natively on macOS, Linux and Windows (arm64 / amd64; not Windows
on ARM) via a script, or via npm (`@qoder-ai/qodercli`), and runs as
`qoder`. It reads and edits files, runs shell commands, searches code and
the web, accepts images and PDFs, supports MCP, skills, plugins, subagents,
hooks, memory, ACP and headless mode, and can generate a Repo Wiki.

Individual plans are Free, Pro, Pro+ and Ultra, with Teams and Enterprise
for organisations; usage is metered in credits. Bring-your-own-key works
with preset providers (Alibaba Cloud Model Studio, DeepSeek, Z.ai, Kimi,
MiniMax, Xiaomi MiMo, OpenAI, Google, OpenRouter) and custom OpenAI- or
Anthropic-compatible endpoints; in the CLI, BYOK is available on individual
plans. The free Pro trial is not available on virtual machines.

**Features:**
- Qoder IDE (Editor + Quest mode), JetBrains plugin, Qoder CLI, Cloud Agents
- Qoder CLI native on macOS, Linux, Windows; headless mode for CI
- BYOK — preset providers plus OpenAI/Anthropic-compatible custom endpoints
- MCP, skills, plugins, subagents, hooks, memory, ACP
- Repo Wiki and knowledge base for codebase documentation
- Image and PDF input
- Plans — Free, Pro, Pro+, Ultra; Teams, Enterprise

**Best for:**
- Long-running delegated tasks (Quest mode, goal mode)
- Teams standardising on Qwen and other Chinese model providers
- Generating repository documentation (Repo Wiki)

---

### Qwen Code <a name="qwen-code"></a>

_Alibaba's Apache-2.0 coding agent for terminal, editor and desktop — multi-protocol, with any third-party provider or local model._

<sub>★ 30.9k · v0.28.4 (2026-11-22)</sub>

**Site:** [https://qwenlm.github.io/qwen-code-docs/](https://qwenlm.github.io/qwen-code-docs/) · **Repo:** [https://github.com/QwenLM/qwen-code](https://github.com/QwenLM/qwen-code) · **License:** open-source · **Deployment:** cli

Qwen Code is "the open-source AI coding agent for your terminal, editor,
desktop, browser, and chat", from Alibaba's Qwen team, licensed
Apache 2.0. It is developed alongside the Qwen models but is
multi-protocol: it
"Supports OpenAI, Anthropic, Gemini, and Qwen APIs. Any third-party
provider or local model (Ollama / vLLM)."

It ships subagents, agent teams, auto-memory, skills and MCP. Editor
integrations are a VS Code companion extension (beta), Zed and JetBrains;
there is also a desktop app (macOS, Windows, Linux), web UI, SDKs and
chat integrations.

The Qwen OAuth free tier was discontinued on 2026-04-15; the recommended
setup is Alibaba ModelStudio (Coding Plan / Token Plan / API key).

**Features:**
- Terminal agent, Apache 2.0
- OpenAI, Anthropic, Gemini and Qwen API protocols; local models via Ollama / vLLM
- Subagents, agent teams, auto-memory, skills
- MCP support
- VS Code (beta), Zed and JetBrains integrations; desktop app

**Best for:**
- Qwen-model users who want a first-party agent
- Open-source agent with local-model support
- Teams mixing Chinese and Western model providers

---

### Reliant <a name="reliant"></a>

_Source-available (BSL 1.1) desktop and web app that runs coding agents through YAML workflows kept in your repo, with check-until-green loops, parallel attempts in git worktrees, approvals and event triggers._

<sub>★ 81 · v1.28.1 (2026-11-22)</sub>

**Site:** [https://reliantlabs.io](https://reliantlabs.io) · **Repo:** [https://github.com/reliant-labs/reliant](https://github.com/reliant-labs/reliant) · **License:** source-available · **Deployment:** local

Reliant, by Reliant Labs, is an agent harness: a desktop app (macOS,
Windows and Linux) and a web app where you chat with coding agents, plus
workflows that run them on their own. A workflow is a YAML file in
`.reliant/workflows/`, versioned with your code: a graph of agent, shell,
approval and integration steps joined by edges that carry conditions. A
run starts by hand, on a schedule or webhook, or from a GitHub, Slack,
Gmail or Twilio event
([automations](https://docs.reliantlabs.io/automations/overview)).

Two built-in workflows show the shape. Get It Right implements a change,
runs your lint, test and build commands, has a separate reviewer agent
judge the result, and loops until the checks pass and the reviewer agrees
([docs](https://docs.reliantlabs.io/guides/get-it-right)). Best of Three
has three agents attempt the same task in separate git worktrees, then a
reviewer picks the best attempt or combines them
([docs](https://docs.reliantlabs.io/guides/best-of-three)). Agents can
also spawn sub-agents.

Running agents on your own computer is free with your own model API key
or a provider subscription
([AI providers](https://docs.reliantlabs.io/settings/api-keys)). Cloud
machines, which keep working after the laptop is closed, are a paid plan
([pricing](https://reliantlabs.io/pricing)). Reliant is source-available,
not open source: it is licensed under the Business Source License 1.1, and
each release becomes Apache-2.0 four years after it is published
([LICENSE](https://github.com/reliant-labs/reliant/blob/main/LICENSE)). The
SDKs in `sdk/` are Apache-2.0.

**Features:**
- Desktop app (macOS, Windows, Linux) and web app
- Workflows as YAML files in the repo, with agent, shell, approval and integration steps
- Conditional edges and loops, such as implement, check and review until lint, tests and build pass
- Parallel attempts in separate git worktrees, with a reviewer that picks or combines them
- Triggers from schedules, webhooks, GitHub, Slack, Gmail and Twilio events
- Free on your own computer with your own model key; paid cloud machines

**Best for:**
- Running a repeatable implement, test and review process instead of one-off prompts
- Automating pull-request review or issue work from GitHub events or a schedule
- Comparing several agent attempts at one task before keeping one

---

### SCODE <a name="scode"></a>

_Open-source terminal coding runtime with persistent sessions, MCP tooling, and cloud or local model support._

<sub>★ 0 · v1.0.2 (2026-10-06)</sub>

**Site:** [https://github.com/sidra-ai-development/scode](https://github.com/sidra-ai-development/scode) · **Repo:** [https://github.com/sidra-ai-development/scode](https://github.com/sidra-ai-development/scode) · **License:** open-source · **Deployment:** cli

SCODE is an Apache-2.0 terminal coding runtime focused on persistent execution
sessions. It can read and edit files, search a workspace, run shell commands,
keep sessions alive across turns, and connect MCP tools.

It supports cloud model providers and local model paths, including MLX on
Apple Silicon and Ollama across macOS, Windows, and Linux. The runtime is
derived from the ZCode architecture and is maintained independently by
SIDRA AI Development with upstream attribution preserved in the repository.

**Features:**
- Persistent terminal coding sessions
- File read, edit, search, and shell execution tools
- MCP client and server integration
- Cloud providers plus local MLX and Ollama model paths
- Cross-platform packaging for macOS, Windows, and Linux

**Best for:**
- Long-running coding work that benefits from persistent execution state
- Connecting coding workflows to MCP tools
- Running coding workflows with cloud or local models

---

### Sourcegraph Cody (Enterprise only) <a name="sourcegraph-cody"></a>

_Sourcegraph's code-search-backed coding assistant — now sold only as part of Sourcegraph Enterprise; Cody Free and Pro were discontinued in July 2025._

**Site:** [https://sourcegraph.com/docs/cody](https://sourcegraph.com/docs/cody) · **License:** commercial · **Deployment:** local

Cody pairs an AI assistant with Sourcegraph's code search and code graph,
which is why it is aimed at very large codebases and monorepos. Its docs
describe it as "Supported on Sourcegraph Enterprise", available in VS Code,
JetBrains, Visual Studio and the web app, plus a Cody CLI.

Individual plans are gone: Sourcegraph stopped Cody Free and Cody Pro
signups on 2025-06-25 and cut off access on 2025-07-23, while stating that
"Cody Enterprise customers are not affected by these changes." The client
is no longer developed in the open: the public source now lives in
`sourcegraph/cody-public-snapshot`, archived since 2025-08-01.

Sourcegraph's newer agent, Amp, spun out as an independent company in
December 2025 (see Amp); Sourcegraph itself now focuses on code search.

---

### Tale <a name="tale"></a>

_Open-source workspace where teams assign tasks to reusable AI agents, run coding harnesses in sandboxes, and review the results._

<sub>★ 47 · v0.5.107 (2026-11-16)</sub>

**Site:** [https://tale.dev/](https://tale.dev/) · **Repo:** [https://github.com/tale-project/tale](https://github.com/tale-project/tale) · **License:** open-source · **Deployment:** self-hosted

Tale is an open-source project workspace for teams and AI agents. People and
agents share project boards: tasks are assigned to reusable agents, coding
harnesses run in isolated sandboxes, and the resulting changes and
deliverables are reviewed in the same place, with audit records and run
history.

The full feature set ships in the free, MIT-licensed Community edition, which
you self-host (on-premises and air-gapped setups are documented); the paid
Enterprise plan adds support and services, not features. Models are your own
providers at their rates. A team workspace also exposes an MCP endpoint for
its knowledge and automations.

**Features:**
- Shared project boards for people and reusable AI agents
- Sandboxed coding-harness runs
- Review of changes and deliverables, with audit records and run history
- Self-hosted Community edition (MIT); Enterprise plan for support
- MCP endpoint for workspace knowledge and automations

**Best for:**
- Delegating coding tasks to AI agents and reviewing the results as a team
- Coordinating several agents and people on one project
- Running agent work on your own infrastructure

---

### YYLO <a name="yylo"></a>

_MIT-licensed CLI that orchestrates other coding agents (Claude Code, Codex, Gemini CLI, Cursor, Pi) through typed tasks, isolated Git worktrees and recorded evidence._

<sub>★ 69 · cli-v0.2.1-rc.1 (2026-08-29)</sub>

**Site:** [https://yylo.dev](https://yylo.dev) · **Repo:** [https://github.com/yylo-dev/yylo](https://github.com/yylo-dev/yylo) · **License:** open-source · **Deployment:** cli

YYLO (pronounced "why-lo") is not a coding agent of its own: it is a
command-line orchestrator that hands bounded tasks to the coding agents you
already use (subagents: Claude Code, OpenAI Codex, Gemini CLI, Cursor and
Pi) and keeps a record of what happened. Each task runs in its own Git
worktree cut from an exact base commit; the result goes through validation
and a one-task merge step, and YYLO keeps receipts (task, session, model,
test evidence, merge outcome) so the change can be inspected later.

It installs from npm as `@yylo/cli` (commands `yylo` and `yy`, plus `ypl`
as a shortcut for a live Pi terminal session) and needs Node.js 20.10+ and
Git. Agents and their provider credentials are installed and configured
separately. Task records live in the separate YYLO Ledger (a Git-native
task store, on PyPI), and YYLO Benchmark compares agent attempts; `yy
ledger` and `yy benchmark` call those packages, which are installed on
their own. Agent skills ship separately in yylo-dev/yylo-skills.

It is an early project (0.2.x releases), built mostly by one developer.
The project's own site states that PR, deployment and production-outcome
features are direction, not the current release.

**Features:**
- Dispatches tasks to Claude Code, Codex, Gemini CLI, Cursor or Pi as subagents
- Per-task Git worktrees from an exact base commit
- Typed task lifecycle (start, run, status, checkpoint, preflight, finish)
- Validation evidence tied to exact inputs, and a guarded one-task merge (`merge land`)
- Read-only `watch` command to observe runs without changing them
- JSON / NDJSON machine output for task, merge and integration commands
- Model shortcuts per subagent (for example `:sonnet`, `:opus`, `:gpt`)

**Best for:**
- Running several coding agents on bounded tasks without them touching your main checkout
- Keeping an auditable record of which agent and model produced which change
- Repeatable agent loops in CI or scripts with machine-readable output

---

## Testing & QA agents

Tools your coding agent uses to test what it built: they run the real app, decide pass or fail and keep the evidence.

### agent-qa <a name="agent-qa"></a>

_Lets your coding agent test the app it just built. You write the test as plain sentences, it clicks through the real web, Android or iOS app and returns pass or fail with screenshots._

<sub>★ 820 · v0.3.10 (2026-11-19)</sub>

**Site:** [https://vostride.com](https://vostride.com) · **Repo:** [https://github.com/vostride/agent-qa](https://github.com/vostride/agent-qa) · **License:** source-available · **Deployment:** cli

A test is a short YAML file whose steps are plain sentences ("log in as
the test user, open settings, check dark mode switches"). For each step
agent-qa reads the screen's accessibility tree, and a screenshot when the
model can see images, lets the model pick a click or a keystroke, then
checks the result. Web runs use Playwright in a browser it installs;
Android and iOS run through Appium, which you install, and iOS needs a
Mac with Xcode ([how a run works](https://vostride.com/docs/agent-qa/how-it-works.md)).
It does not test desktop apps.

You bring the model: a Claude or Codex subscription, any OpenAI- or
Anthropic-style endpoint including a local server, or Gemini
([models](https://vostride.com/docs/agent-qa/configuration/models.md)).
After each run it writes what it learned about your app (facts,
cautions, replayable steps) as files you commit in `agent-qa-knowledge/`;
code checks a note before it is used, and runs in CI only propose notes
([memory](https://vostride.com/docs/agent-qa/memory.md)). Coding agents
drive it through a local MCP server with 20 tools to write, run and
refine tests and read the evidence
([MCP](https://vostride.com/docs/agent-qa/mcp.md)).

Free; you pay for your own model and machines
([pricing](https://vostride.com/pricing.md)). Licensed FSL-1.1-ALv2,
source-available. Usage events go to PostHog and error reports to
Sentry unless you set `analytics.privacy: true`
([safety](https://vostride.com/docs/agent-qa/safety.md)). Early: one
main author, and the README says to expect bugs.

**Features:**
- Plain-sentence end-to-end tests for web (Playwright), Android and iOS (Appium)
- Bring your own model, local models included
- Learns notes about your app between runs, kept as reviewable files in git
- Local MCP server so Claude Code and other agents write and run the tests
- Step-by-step screenshots and evidence in a local dashboard

**Best for:**
- Letting a coding agent check its own work in the running app, not just in unit tests

---

<!-- LIST:END -->

## Contributing

Submit a PR with a YAML entry following the schema in `entries/`. Each entry needs verifiable receipts — pricing must link to the pricing page, feature claims must be testable. Generic marketing copy gets rejected.

## License

MIT.