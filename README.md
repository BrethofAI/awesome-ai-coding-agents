# awesome-ai-coding-agents

> Honest comparison of AI coding assistants in December 2026. What each one does well, what it does badly, which to pick for your situation. No sponsored placements, no affiliate links, no paid rankings.

Maintained by [Brethof AI](https://brethof.ai). Companion to [awesome-llms-txt](https://github.com/BrethofAI/awesome-llms-txt) — this list goes deeper on one category.

---

## Quick decision tree

Pick by what matters to you. (Top to bottom — first match wins.)

- **Want a desktop chat app that also runs a coding agent (Claude Code) and MCP?** → **[Claude Desktop](#claude-desktop)**
- **Want the same Claude power but in your terminal / CI?** → **[Claude Code](#claude-code)**
- **Already pay for ChatGPT (Plus or above) and want a terminal agent?** → **[OpenAI Codex CLI](#codex-cli)**
- **Want a capable terminal agent with a free tier?** → **[Antigravity CLI (Google Antigravity)](#antigravity-cli)**
- **Want it free + open source?** → **[OpenCode](#opencode)** / **[Kilo Code](#kilo-code)** / **[goose](#goose)** / **[Pi](#pi)** / **[Zed](#zed)**
- **Want a minimal harness you extend yourself (plugins / extensions)?** → **[Pi](#pi)** / **[DeepSeek Harness (dsh)](#deepseek-harness)**
- **Need to run 100% locally with your own LLM?** → **[OpenCode](#opencode)** / **[goose](#goose)** / **[Pi](#pi)** / **[Qwen Code](#qwen-code)** / **[Zed](#zed)** / **[Crush](#crush)**
- **Want frontier models picked for you, remote machines (orbs) and shared team threads?** → **[Amp](#amp)**
- **Already pay for GitHub and want zero setup?** → **[GitHub Copilot](#github-copilot)**
- **Want a polished IDE replacement (closed-source)?** → **[Grok Build (formerly Cursor)](#cursor)** / **[Devin Desktop (formerly Windsurf)](#devin-desktop)** / **[Qoder (incl. Qoder CLI)](#qoder)**
- **Want a fast open-source editor that can run any agent?** → **[Zed](#zed)**
- **Want to run several agents side by side?** → **[Orca](#orca)** / **[T3 Code](#t3-code)** / **[OpenHands](#openhands)** / **[Warp](#warp)**
- **Heavy AWS stack, moving off Amazon Q Developer, or want a spec before code?** → **[Kiro (successor to Amazon Q Developer)](#kiro)**
- **Standardised on Qwen models?** → **[Qwen Code](#qwen-code)** / **[Qoder (incl. Qoder CLI)](#qoder)**
- **Using DeepSeek models?** → **[DeepSeek Harness (dsh)](#deepseek-harness)**
- **In the Tencent Cloud / WeChat ecosystem?** → **[WorkBuddy Code (formerly CodeBuddy)](#codebuddy)**

---

## Head-to-head comparison (December 2026)

| Dimension | Amp | Antigravity CLI (Google Antigravity) | Claude Code | Claude Desktop | Crush | DeepSeek Harness (dsh) | Devin Desktop (formerly Windsurf) | GitHub Copilot | goose | Grok Build (formerly Cursor) | Kilo Code | Kiro (successor to Amazon Q Developer) | OpenAI Codex CLI | OpenCode | Pi | Qoder (incl. Qoder CLI) | Qwen Code | WorkBuddy Code (formerly CodeBuddy) | Zed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Pricing tiers (no prices — see each vendor)** | Hobby (free), Individual (Megawatt / Gigawatt), Teams, Enterprise; paid credits at API prices beyond a tier ([pricing](https://ampcode.com/pricing)) | Free individual quota, Google AI Pro, Google AI Ultra (AI-credit overages on Pro/Ultra); teams via Gemini Enterprise (Google Cloud) ([pricing](https://antigravity.google/pricing)) | Pro, Max (5x / 20x), Team, Enterprise (not Free); or Console / API billing; or via a cloud provider ([pricing](https://claude.com/pricing)) | Free (chat only), Pro, Max (5x / 20x), Team, Enterprise — Claude Code and Cowork need Pro or above ([pricing](https://claude.com/pricing)) | Free (you pay your model provider); optional Charm Hyper, by subscription or prepaid | Free (open source); you pay your model provider (DeepSeek API is pay-as-you-go) | Free, Pro, Max, Teams, Enterprise ([pricing](https://devin.ai/pricing)) | Free, Student, Pro, Pro+, Max, Business, Enterprise (Pro free for eligible teachers / OSS maintainers) ([pricing](https://github.com/features/copilot/plans)) | Free (open source); you pay your model provider | Free, Plus, Premium, Super, Ultra, Teams, Enterprise (part of the X subscription; older Cursor plans keep working) ([pricing](https://grok.com/pricing)) | Free & Open Source, Teams, Enterprise; optional Kilo Pass ([pricing](https://kilo.ai/pricing)) | Free, Pro, Pro+, Pro Max, Power, Enterprise (Amazon Q Developer: no new signups since 2026-05-15) ([pricing](https://kiro.dev/pricing)) | CLI/IDE included in ChatGPT Plus, Pro, Business, Edu, Enterprise (Free & Go: desktop app only); or API-key billing ([pricing](https://learn.chatgpt.com/docs/pricing)) | Free (open source); optional [OpenCode Zen](https://opencode.ai/zen) (pay-as-you-go), [Go / Go Plus](https://opencode.ai/go) subscriptions, [Enterprise](https://opencode.ai/enterprise) | Free (open source); you pay your model provider or use a subscription via `/login` | Free, Pro, Pro+, Ultra; Teams, Enterprise (credits) ([pricing](https://qoder.com/pricing)) | Free (open source); you pay your model provider | Free, Pro, Team (credits) ([pricing](https://www.codebuddy.ai/pricing)) | Personal (free), Pro, Business, Student ([pricing](https://zed.dev/pricing)) |
| **Open source** | Closed (Amp Inc.) | Closed (CLI repo is README/changelog only); Python SDK Apache 2.0 but needs a compiled runtime | Closed — public repo has changelog, plugins and issues only (all rights reserved) | Closed (Anthropic) | Source-available (FSL-1.1-MIT; MIT after two years) | MIT ✅ | Closed (Cognition; VS Code-based) | Closed (Microsoft) | Apache 2.0 ✅ | Closed | MIT ✅ | Closed (AWS) | Apache 2.0 ✅ | MIT ✅ | MIT ✅ | Closed (Alibaba) | Apache 2.0 ✅ | Closed (Tencent; proprietary CLI licence) | GPL-3.0-or-later ✅ (parts Apache 2.0) |
| **Bring your own model** | Amp picks the models; Model Routing sends them through your own keys, subscriptions (ChatGPT), Bedrock / Google Cloud, OpenRouter or custom URLs | Model menu (Gemini; third-party models on Ultra); CLI accepts your own Gemini API key; no other BYOK | Claude models only — Anthropic, Amazon Bedrock, Claude Platform on AWS, Google Cloud's Agent Platform, Microsoft Foundry, or an LLM gateway | No — Claude models only (Enterprise can route via Google Cloud's Agent Platform or an LLM gateway) | Yes — any OpenAI- or Anthropic-compatible API, Bedrock, Vertex AI, OpenRouter | Yes — DeepSeek, Anthropic, OpenAI, Kimi, GLM and custom OpenAI/Anthropic-format endpoints | Model menu + Adaptive router; BYOK not documented in current Devin docs | Model picker; BYOK for any compatible provider in VS Code, Copilot CLI and the Copilot app | Yes — 15+ providers, custom OpenAI/Anthropic/Ollama-compatible providers, subscriptions via ACP | Chat models only, from Premium up — OpenAI, Anthropic, Google, Azure, Bedrock keys; Tab stays on built-in models | Yes — BYOK, or 500+ models via Kilo | Multi-provider menu (Anthropic, OpenAI, open-weight); BYOK not documented | Yes — custom model providers in config.toml | Yes — models.dev provider catalog plus custom providers | Yes — 15+ providers, custom providers via `models.json` or extensions | Yes — preset providers + OpenAI/Anthropic-compatible endpoints (CLI: individual plans) | Yes — OpenAI, Anthropic, Gemini and Qwen APIs; any third-party provider | Yes in the CLI — custom OpenAI-format models via models.json | Yes — own API keys, existing subscriptions, gateways |
| **Local LLM support** | Not documented (custom OpenAI/Anthropic-compatible URL connections exist; local use not described) | No in CLI / desktop / IDE (Antigravity SDK only) | No — Anthropic doesn't support routing to non-Claude models | No | Yes — Ollama, llama.cpp, LM Studio (models found automatically) | Yes — via Ollama (`ollama launch dsh`) or custom local endpoints | Not documented | Yes — VS Code (Ollama extension, offline without a plan) and Copilot CLI (Ollama / vLLM / Foundry Local) | Yes — Ollama, LM Studio, Docker Model Runner, Ramalama | No official support — every request, even BYOK, goes through Cursor's backend | Yes — Ollama, LM Studio | Not documented | Yes — `--oss` with Ollama or LM Studio | Yes — Ollama, LM Studio, vLLM (auto-discovered) | Yes — llama.cpp router; Ollama, LM Studio, vLLM, SGLang via `models.json` | Not documented | Yes — Ollama, vLLM | Yes in the CLI — OpenAI-format local endpoints (e.g. Ollama) via models.json | Yes — local or self-hosted endpoints |
| **Multi-file edits / refactor** | Agentic — modes plus Search / Oracle / Librarian subagents | Agentic; subagents, background agents, walkthrough artifacts | Excellent — agentic, plans + executes across many files | Excellent — Code tab runs Claude Code (parallel sessions, visual diff review) | Agentic | Agentic (Standard mode: file editing, shell, search, planning) | Strong (Devin Local agent, replaced Cascade; same harness as Devin CLI) | Good (Agent mode in IDEs; Copilot CLI; Copilot app parallel sessions) | Agentic (Developer extension: shell + file editing) | Strong (many agents in parallel) | Agentic | Spec-driven: requirements → design → tasks, then the agent implements | Agentic, sandboxed | Agentic (`build` agent; `plan` agent that does not edit project files) | Agentic; minimal by design (no built-in sub-agents or plan mode — add via extensions) | Agentic — Quest mode, plan and goal modes, subagents | Agentic (subagents, agent teams) | Agentic (sub-agents, agent teams) | Agentic (parallel agents in git worktrees) |
| **Codebase awareness** | Search subagent, AGENTS.md, Librarian for external code | AGENTS.md / GEMINI.md rules; code search | Reads files on demand, very strong with hooks | Code tab: Claude Code reads the repo on demand; chat/Cowork: local folder access + MCP | Language servers (LSP) for extra context | LSP navigation subsystem | RAG-based indexing + Fast Context retrieval | Indexed for paid users | `.goosehints` / AGENTS.md; code analysis in the Developer extension | Local Instant Grep index + Explore subagent (no stored codebase embeddings) | Opt-in Codebase Indexing (semantic search with embeddings) | Steering files + specs | AGENTS.md project instructions | AGENTS.md instructions, references to outside directories (V2 dropped LSP diagnostics) | AGENTS.md / SYSTEM.md, skills; context controlled via extensions | Repo Wiki, knowledge base, memory, AGENTS.md | LSP integration, auto-memory | Cross-file understanding; memory; large-codebase / monorepo guidance | Agent tools for text search, file search and diagnostics |
| **Visual / image input** | Yes — paste (Ctrl+V) or drag images into the CLI | Yes — paste images into the CLI prompt | Yes — drag-and-drop, paste (Ctrl+V; Alt+V on Windows) or file path | Yes — drag in screenshots, PDFs, images for visual debugging | Unverified | Yes — per-model image input setting | Unverified | Yes — images/PDFs in Copilot CLI with vision models | Unverified | Yes — drag-and-drop or paste images into the prompt | Unverified | Unverified | Yes — `--image` | Yes — image attachments (PNG, JPEG, GIF, WebP) for image-capable models | Yes — paste or drag into a compatible terminal | Yes — images and PDFs (CLI) | Unverified | Yes — images for vision models (CLI) | Unverified |
| **IDE coverage** | Terminal CLI; web; macOS / iOS apps; editor connection for VS Code, Cursor, Windsurf, Zed, Neovim | Terminal CLI (`agy`); Antigravity 2.0 desktop; Antigravity IDE; VS Code, Visual Studio, JetBrains, Zed, Xcode extensions | Terminal CLI; VS Code + JetBrains; desktop app; web (claude.ai/code); iOS/Android; Slack; GitHub Actions / GitLab CI | Editor-agnostic — works alongside any IDE via filesystem MCP; includes Claude Code | Terminal; Zed and JetBrains via ACP | Local Web UI; desktop app (macOS, Windows); no IDE plugin | Standalone IDE (VS Code-based); Devin CLI; ACP agents; JetBrains via ACP (legacy Windsurf plugins in maintenance mode) | VS Code, Visual Studio, JetBrains, Eclipse, Xcode, Neovim; Copilot CLI; Copilot app (desktop) | Desktop app; CLI; API (no IDE plugin documented) | Desktop app (Agents Window + VS Code-based IDE); terminal TUI; ACP; Cloud Agents on the web | VS Code, JetBrains, CLI, cloud | Kiro IDE, Kiro CLI, web, iOS, Kiro Crew; ACP editors | Terminal CLI; VS Code / Cursor / Windsurf extension; Xcode + JetBrains integrations; ChatGPT desktop app (macOS, Windows, Linux preview) | Terminal TUI; desktop app; web UI; ACP agent for Zed and other ACP clients (no IDE extension in V2 docs) | Terminal TUI; print/JSON, RPC, SDK | Qoder IDE (macOS, Windows); JetBrains plugin; Qoder CLI; ACP | Terminal CLI; VS Code (beta), Zed, JetBrains; desktop app | IDE; VS Code + JetBrains plugins; terminal agent; Zed via ACP | Is the editor (macOS, Linux, Windows) |
| **Privacy posture** | No training unless you opt in (never on Enterprise); minimal data retention with providers; SOC 2 Type II | Individual: interactions used to improve Google products (human review possible; opt-out in Settings); Enterprise: Google Cloud terms | Account-dependent: Free / Pro / Max under Consumer Terms (training if the setting is on); Team / Enterprise / API under Commercial Terms (no training, 30-day retention) | Account-dependent: Free / Pro / Max under Consumer Terms (training if the setting is on); Team / Enterprise / API under Commercial Terms (no training) | You pick the provider; can be fully local | Runs locally; code goes to the provider you choose; can be fully local | By default data may be used for training; paid plans can opt out (then Zero Data Retention); Enterprise never trained on without consent; SOC 2 Type II | Microsoft cloud; enterprise gates; local BYOK possible in VS Code | Runs locally; code goes to the provider you choose; can be fully local | Privacy Mode: no training, zero-retention agreements with most providers (on by default for Enterprise); own API keys are not covered | BYOK or Kilo-routed models; can be fully local | Free and individual (incl. paid social / Builder ID) users: content may be used for service improvement unless opted out; enterprise users (IAM Identity Center / IdP): not used; individual data stored in us-east-1 | OpenAI cloud (ChatGPT or API terms), or fully local with `--oss` | You pick the provider; can be fully local | You pick the provider; can be fully local | Singapore operator; data stored in US, Singapore, Japan; LLM providers incl. Qwen and Kimi; training policy unverified | You pick the provider; can be fully local | Unverified — docs state only general measures; CLI README: feedback not used for model training | Prompts and code not kept by default; no-training commitments for hosted models; can be fully local |
| **Best use case** | Multi-model agent with remote orbs and shared team threads | Free Google terminal agent; former Gemini CLI free / Pro / Ultra users | Power users, big refactors, terminal-first workflows, CI integration | Architecture / planning sessions, visual debugging, MCP-extended workflows alongside any editor | Terminal agent with any model and language-server context | DeepSeek users; plugin-built custom harnesses | Cursor alternative, especially alongside Devin cloud agents | Already on GitHub, want zero friction | Open-source local agent with a desktop UI and MCP extensions | Polished AI editor and many agents at once, closed source | One open-source agent across VS Code, JetBrains and terminal | AWS shops, spec-first teams, Amazon Q Developer migrations | ChatGPT subscribers; open-source terminal agent with a sandbox | Vendor-neutral open-source terminal agent; fully local setups | Minimal, hackable harness you extend yourself | Delegated long-running tasks; Qwen-ecosystem teams | Qwen-model users; open-source agent with local models | Tencent Cloud / WeChat-ecosystem teams; CLI agent with custom model endpoints | Fast open-source editor that runs any agent |

---

<!-- LIST:START -->
## Tools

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

### Crush <a name="crush"></a>

_Charm's terminal coding agent — any model, language-server context and a polished interface; source-available, not open source._

**Site:** [https://crush.charm.land](https://crush.charm.land) · **Repo:** [https://github.com/charmbracelet/crush](https://github.com/charmbracelet/crush) · **License:** source-available · **Deployment:** cli

Crush is the coding agent from Charm, the makers of Bubble Tea and other
terminal tools. It runs in terminals on macOS, Linux, Windows, Android and
the BSDs, and installs with `npm install -g @charmland/crush`, Homebrew,
Winget or Go.

It connects to Anthropic, OpenAI, Gemini, OpenRouter, Amazon Bedrock and
Vertex AI, to any API in the OpenAI or Anthropic format, and to local
servers such as Ollama, llama.cpp and LM Studio, whose models it finds by
itself. You can switch models in the middle of a session and keep the
context. Charm also sells access to open-weight models under the name
Hyper, by subscription or prepaid.

Crush uses language servers for extra context about the code. It takes MCP
servers, hooks and skills, and `crush acp` makes it the agent inside Zed or
a JetBrains IDE. The licence is FSL-1.1-MIT: you can read and use the
source, but not build a competing product from it, and each release becomes
MIT after two years.

**Features:**
- Terminal agent for macOS, Linux, Windows, Android and BSD
- Any OpenAI- or Anthropic-compatible API; Bedrock, Vertex AI, OpenRouter
- Finds the models of Ollama, llama.cpp and LM Studio by itself
- Switch models mid-session, several sessions per project
- Language servers (LSP), MCP servers, hooks, skills
- ACP agent for Zed and JetBrains IDEs

**Best for:**
- Terminal users who want a well-made interface and a free choice of model
- Projects where language-server context helps
- Local models without writing configuration by hand

---

### DeepSeek Harness (dsh) <a name="deepseek-harness"></a>

_DeepSeek's MIT-licensed "everything is a plugin" agent harness — a coding agent out of the box, run as a local Web UI or desktop app, with DeepSeek, other providers or local models._

<sub>★ 301.2k · last push 2026-12-26</sub>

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

<sub>★ 58.3k · v1.64.0 (2026-12-17)</sub>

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

### Grok Build (formerly Cursor) <a name="cursor"></a>

_The AI code editor known as Cursor until 2026-11-30 — desktop app with an Agents Window and an IDE, cloud agents, and a terminal companion._

**Site:** [https://grok.com/build](https://grok.com/build) · **License:** commercial · **Deployment:** local

Cursor became Grok Build on 2026-11-30. SpaceX completed its acquisition
of Cursor in August 2026, and the coding products of both teams now carry
one name: Cursor is the Grok Build desktop app, and the Grok Build TUI
(`grok`) is its terminal companion, now running on Cursor's agent harness.
The announcement says the core app is unchanged: "the IDE, your agent
sessions, and third-party models all work as they did before".

The desktop app has two faces. The Agents Window is built for running many
agents in parallel and was rewritten for this release (open beta); it no
longer sits on the IDE's VS Code internals. The editor is the VS Code-based
IDE with inline edits, Tab autocomplete and an agent that works across
files. Cloud Agents run in isolated virtual machines, agents can work over
SSH, and Projects let several people and their agents share one context.

It is closed source. Plans are Free, Plus, Premium, Super, Ultra, Teams and
Enterprise, sold as part of the X subscription; older Cursor plans keep
working. The included usage covers its own models (Grok and Composer).
Third-party models such as Claude and Gemini start at Premium and are paid
on top from prepaid credit, and Plus takes no API keys of your own. Your own
keys (OpenAI, Anthropic, Google, Azure, AWS Bedrock) work for chat models
only; Tab completion stays on the built-in models.

**Features:**
- Agents Window for many agents in parallel, plus a VS Code-based IDE
- Cloud Agents, automations and agents over SSH
- Shared team Projects, code review with Bugbot
- Tab autocomplete on built-in models
- Grok and Composer models included; Claude, Gemini and others from Premium up, paid separately
- Terminal companion (`grok`), interactive, headless or over ACP
- MCP servers, skills, hooks, plugins

**Best for:**
- Developers who want a polished AI editor and accept closed source
- Teams that run many agents and review what comes back
- People moving from VS Code who want more AI than extensions provide

---

### Kilo Code <a name="kilo-code"></a>

_MIT-licensed coding agent for VS Code, JetBrains and the CLI with 500+ models, BYOK and local models._

<sub>★ 28.4k · v7.11.3 (2026-12-23)</sub>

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

### OpenAI Codex CLI <a name="codex-cli"></a>

_OpenAI's open-source (Apache 2.0) coding agent that runs locally in your terminal, with IDE extensions and the ChatGPT desktop app on the same harness._

<sub>★ 140.3k · rust-v0.180.0 (2026-12-23)</sub>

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

<sub>★ 236.9k · v2.6.7 (2026-12-22)</sub>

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

### Pi <a name="pi"></a>

_MIT-licensed minimal agent harness for the terminal (Earendil) — 15+ providers, local models, and everything else built as extensions; 1.0 shipped 2026-10-01._

<sub>★ 130k · v1.12.0 (2026-12-25)</sub>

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

<sub>★ 31.6k · v0.32.0 (2026-12-26)</sub>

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

### WorkBuddy Code (formerly CodeBuddy) <a name="codebuddy"></a>

_Tencent Cloud's AI coding assistant, called CodeBuddy until December 2026 — IDE, VS Code and JetBrains plugins, and the CodeBuddy Code terminal agent with MCP and custom (incl. local) models._

**Site:** [https://www.codebuddy.ai](https://www.codebuddy.ai) · **License:** commercial · **Deployment:** local

CodeBuddy was renamed WorkBuddy Code in December 2026: "Same Product, Same
Account — Just A New Name". Its documentation and commands still use the
old name, and so does the text below.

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

### Zed <a name="zed"></a>

_Fast open-source code editor with its own agent, which also runs Claude, Codex, OpenCode and other agents side by side._

**Site:** [https://zed.dev](https://zed.dev) · **Repo:** [https://github.com/zed-industries/zed](https://github.com/zed-industries/zed) · **License:** open-source · **Deployment:** local

Zed is a native code editor for macOS, Linux and Windows, released under
GPL-3.0-or-later with parts under Apache 2.0. It has its own Zed Agent and
is home to the Agent Client Protocol (ACP), through which other agents,
among them Claude, Codex, OpenCode, Copilot and Pi, run inside the editor.
Any command-line agent can also run in a terminal thread.

You choose where the model comes from: models hosted by Zed, your own API
key, an existing subscription, a gateway or a local model. Several agents
can work in parallel, each in its own git worktree. The agent supports MCP
servers and skills, and tool permissions decide what it may do by itself.

Personal is free and works with your own keys or external agents. Pro and
Business add models hosted by Zed. Edit predictions come from Zeta, Zed's
own open-source model, or from another provider. Zed says it does not keep
prompts or code context by default.

**Features:**
- Native editor (macOS, Linux, Windows), GPL-3.0-or-later
- Zed Agent plus external agents over ACP and in terminal threads
- Hosted models, own API keys, existing subscriptions, gateways, local models
- Parallel agents in separate git worktrees
- Edit predictions with Zeta or another provider
- MCP servers, skills, agent profiles, tool permissions

**Best for:**
- Developers who want an open-source editor instead of a VS Code fork
- Using several agents from one editor
- Editing with a local model

---

## Programs that run several agents

They bring the agents you already use into one window and let several work at once. Not in the matrix above, because the model and most of the behaviour come from the agent you run in them.

### OpenHands <a name="openhands"></a>

_Self-hosted platform that runs its own coding agent and others, such as Claude Code and Codex, from one canvas._

**Site:** [https://openhands.dev](https://openhands.dev) · **Repo:** [https://github.com/OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) · **License:** open-source · **Deployment:** self-hosted

OpenHands started as an open-source coding agent and is now also a place to
run others. Its Agent Canvas runs the OpenHands agent next to Claude Code,
Codex, Gemini, Pi, OpenCode or any agent that speaks ACP. You host it
yourself, with `npm install -g @openhands/agent-canvas` or Docker.

The code is MIT-licensed; Teams and Enterprise are paid plans. OpenHands
joined micro1 in December 2026 and says the open-source project continues.

**Features:**
- Own agent plus Claude Code, Codex, Gemini, Pi, OpenCode and any ACP agent
- Self-hosted through npm or Docker
- Open Source, Teams and Enterprise plans

**Best for:**
- Teams that want agents on their own servers
- Comparing agents on the same work

---

### Orca <a name="orca"></a>

_Open-source desktop app that runs Claude Code, Codex and other agents side by side, each in its own git worktree._

**Site:** [https://orca.dev](https://orca.dev) · **Repo:** [https://github.com/stablyai/orca](https://github.com/stablyai/orca) · **License:** open-source · **Deployment:** local

Orca does not bring a model of its own. It runs the agents you already
have, among them Claude Code, Codex, Cursor CLI and Antigravity, with your
own subscriptions. Every task gets its own git worktree and agent session,
so several can work on one repository without getting in each other's way.

Around that it has a file editor, a diff viewer with line comments, a
browser per worktree, scheduled automations and bots that take work from
Slack, Linear or GitHub. It works with remote machines over SSH and has a
mobile companion. MIT-licensed. It sends anonymous telemetry, which you can
turn off.

**Features:**
- Many agents in parallel, one git worktree each
- Diff viewer with comments that go back to the agent
- Remote machines over SSH, or as an Orca server
- Bots from Slack, Linear and GitHub; scheduled automations
- Mobile companion app

**Best for:**
- Giving one task to three agents and keeping the best result
- Working on many branches at once with subscriptions you already pay

---

### T3 Code <a name="t3-code"></a>

_Open-source interface for Claude Code, Codex and other agents on desktop, web and phone._

**Site:** [https://t3.codes](https://t3.codes) · **Repo:** [https://github.com/pingdotgg/t3code](https://github.com/pingdotgg/t3code) · **License:** open-source · **Deployment:** local

T3 Code is a graphical front end for coding agents you already use. It
drives Claude Code, Codex and others with your own subscription or API
key, and adds no model of its own.

It runs as a desktop app on macOS, Windows and Linux, in the browser and on
iOS and Android; `npx t3@latest` starts it without installing. MIT-licensed.

**Features:**
- Desktop, web, iOS and Android
- Uses your own agent subscription or API key
- Starts with `npx t3@latest`

**Best for:**
- A calm graphical interface instead of the terminal
- Following agents from your phone

---

### Warp <a name="warp"></a>

_Modern terminal with a built-in coding agent that also hosts the command-line agents you already use._

**Site:** [https://www.warp.dev](https://www.warp.dev) · **Repo:** [https://github.com/warpdotdev/warp](https://github.com/warpdotdev/warp) · **License:** open-source · **Deployment:** local

Warp is a terminal first: you type normal shell commands in it, and hand a
task to an agent when you want to. It has an agent of its own and also runs
other command-line agents.

The client is open source under AGPL-3.0, with its user-interface libraries
under MIT.

**Features:**
- Full terminal with a built-in agent
- Runs other command-line agents
- Client under AGPL-3.0

**Best for:**
- Developers who live in the terminal and want agents in the same window

---

<!-- LIST:END -->

## Contributing

A tool is here because it is the best of the best at its job, and for no
other reason. We leave out what is merely fine, and we take out what has been
overtaken. Nobody can pay for a place.

**You use something great that is missing?** Open an issue with its link and
tell us what makes it better than the ones here. Mistakes and dead
links are welcome as issues too. How entries are written stands in
[CONTRIBUTING.md](./CONTRIBUTING.md).

**You made the tool?** This list is our own choice, so we don't take
submissions from makers here. Your place is with our two sister projects,
which are open to every working product: add it to
[The Global Almanac](https://theglobalalmanac.com/), the catalog, and
launch it on [Debut Week](https://debutweek.com/submit/), where new software
starts every Monday.

## License

MIT.