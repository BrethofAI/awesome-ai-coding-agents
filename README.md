# awesome-ai-coding-agents

> The best AI coding agents at the end of December 2026, best first: what each one wins at and what it costs you. This changes fast, so the order has a date. The model alone doesn't decide it: what a maker forbids, and how often its filters stop honest work, count too. No sponsored placements, no affiliate links, no paid rankings.

Maintained by [Brethof AI](https://brethof.ai). Companion to [awesome-llms-txt](https://github.com/BrethofAI/awesome-llms-txt) — this list goes deeper on one category.

---

## Quick decision tree

Pick by what matters to you. (Top to bottom — first match wins.)

- **Want the best one overall?** → **[OpenAI Codex CLI](#codex-cli)**
- **Want no company able to stop your work?** → **[OpenCode](#opencode)** / **[Pi](#pi)**
- **Work only with Claude models?** → **[Claude Code](#claude-code)**
- **Want the lowest cost per task, or a small agent you shape yourself?** → **[Pi](#pi)**
- **Switch between models and providers, or run your own local model?** → **[OpenCode](#opencode)** / **[Pi](#pi)**
- **Still write most of the code yourself?** → **[Zed](#zed)**
- **Want an editor where the AI does most of the work?** → **[Grok Build (formerly Cursor)](#cursor)**
- **Is your company on GitHub already?** → **[GitHub Copilot](#github-copilot)**
- **Want to run several agents at once?** → **[Orca](#orca)** / **[T3 Code](#t3-code)**

---

## Head-to-head comparison (December 2026)

| Dimension | OpenAI Codex CLI | Claude Code | Pi | OpenCode | Zed | Grok Build (formerly Cursor) | GitHub Copilot |
|---|---|---|---|---|---|---|---|
| **Pricing tiers (no prices — see each vendor)** | CLI/IDE included in ChatGPT Plus, Pro, Business, Edu, Enterprise (Free & Go: desktop app only); or API-key billing ([pricing](https://learn.chatgpt.com/docs/pricing)) | Pro, Max (5x / 20x), Team, Enterprise (not Free); or Console / API billing; or via a cloud provider ([pricing](https://claude.com/pricing)) | Free (open source); you pay your model provider or use a subscription via `/login` | Free (open source); optional [OpenCode Zen](https://opencode.ai/zen) (pay-as-you-go), [Go / Go Plus](https://opencode.ai/go) subscriptions, [Enterprise](https://opencode.ai/enterprise) | Personal (free), Pro, Business, Student ([pricing](https://zed.dev/pricing)) | Free, Plus, Premium, Super, Ultra, Teams, Enterprise (part of the X subscription; older Cursor plans keep working) ([pricing](https://grok.com/pricing)) | Free, Student, Pro, Pro+, Max, Business, Enterprise (Pro free for eligible teachers / OSS maintainers) ([pricing](https://github.com/features/copilot/plans)) |
| **Open source** | Apache 2.0 ✅ | Closed — public repo has changelog, plugins and issues only (all rights reserved) | MIT ✅ | MIT ✅ | GPL-3.0-or-later ✅ (parts Apache 2.0) | Closed | Closed (Microsoft) |
| **Bring your own model** | Yes — custom model providers in config.toml | Claude models only — Anthropic, Amazon Bedrock, Claude Platform on AWS, Google Cloud's Agent Platform, Microsoft Foundry, or an LLM gateway | Yes — 15+ providers, custom providers via `models.json` or extensions | Yes — models.dev provider catalog plus custom providers | Yes — own API keys, existing subscriptions, gateways | Chat models only, from Premium up — OpenAI, Anthropic, Google, Azure, Bedrock keys; Tab stays on built-in models | Model picker; BYOK for any compatible provider in VS Code, Copilot CLI and the Copilot app |
| **Local LLM support** | Yes — `--oss` with Ollama or LM Studio | No — Anthropic doesn't support routing to non-Claude models | Yes — llama.cpp router; Ollama, LM Studio, vLLM, SGLang via `models.json` | Yes — Ollama, LM Studio, vLLM (auto-discovered) | Yes — local or self-hosted endpoints | No official support — every request, even BYOK, goes through Cursor's backend | Yes — VS Code (Ollama extension, offline without a plan) and Copilot CLI (Ollama / vLLM / Foundry Local) |
| **Multi-file edits / refactor** | Agentic, sandboxed | Excellent — agentic, plans + executes across many files | Agentic; minimal by design (no built-in sub-agents or plan mode — add via extensions) | Agentic (`build` agent; `plan` agent that does not edit project files) | Agentic (parallel agents in git worktrees) | Strong (many agents in parallel) | Good (Agent mode in IDEs; Copilot CLI; Copilot app parallel sessions) |
| **Codebase awareness** | AGENTS.md project instructions | Reads files on demand, very strong with hooks | AGENTS.md / SYSTEM.md, skills; context controlled via extensions | AGENTS.md instructions, references to outside directories (V2 dropped LSP diagnostics) | Agent tools for text search, file search and diagnostics | Local Instant Grep index + Explore subagent (no stored codebase embeddings) | Indexed for paid users |
| **Visual / image input** | Yes — `--image` | Yes — drag-and-drop, paste (Ctrl+V; Alt+V on Windows) or file path | Yes — paste or drag into a compatible terminal | Yes — image attachments (PNG, JPEG, GIF, WebP) for image-capable models | Unverified | Yes — drag-and-drop or paste images into the prompt | Yes — images/PDFs in Copilot CLI with vision models |
| **IDE coverage** | Terminal CLI; VS Code / Cursor / Windsurf extension; Xcode + JetBrains integrations; ChatGPT desktop app (macOS, Windows, Linux preview) | Terminal CLI; VS Code + JetBrains; desktop app; web (claude.ai/code); iOS/Android; Slack; GitHub Actions / GitLab CI | Terminal TUI; print/JSON, RPC, SDK | Terminal TUI; desktop app; web UI; ACP agent for Zed and other ACP clients (no IDE extension in V2 docs) | Is the editor (macOS, Linux, Windows) | Desktop app (Agents Window + VS Code-based IDE); terminal TUI; ACP; Cloud Agents on the web | VS Code, Visual Studio, JetBrains, Eclipse, Xcode, Neovim; Copilot CLI; Copilot app (desktop) |
| **Privacy posture** | OpenAI cloud (ChatGPT or API terms), or fully local with `--oss` | Account-dependent: Free / Pro / Max under Consumer Terms (training if the setting is on); Team / Enterprise / API under Commercial Terms (no training, 30-day retention) | You pick the provider; can be fully local | You pick the provider; can be fully local | Prompts and code not kept by default; no-training commitments for hosted models; can be fully local | Privacy Mode: no training, zero-retention agreements with most providers (on by default for Enterprise); own API keys are not covered | Microsoft cloud; enterprise gates; local BYOK possible in VS Code |
| **Best use case** | ChatGPT subscribers; open-source terminal agent with a sandbox | Power users, big refactors, terminal-first workflows, CI integration | Minimal, hackable harness you extend yourself | Vendor-neutral open-source terminal agent; fully local setups | Fast open-source editor that runs any agent | Polished AI editor and many agents at once, closed source | Already on GitHub, want zero friction |

---

<!-- LIST:START -->
## Tools

### OpenAI Codex CLI <a name="codex-cli"></a>

_OpenAI's open-source (Apache 2.0) coding agent that runs locally in your terminal, with IDE extensions and the ChatGPT desktop app on the same harness._

**First for now. It is level with Claude Code on Terminal-Bench 4.1 at less than half the cost, its sandbox is on by default, and it is where most people who switch are going. Its filters stop honest work too.**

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

What to know before you switch: its security filter also stops harmless
work. The maintainer of core-js was
[blocked 63 times in one week](https://codex.danielvaughan.com/2026/11/27/codex-cybersecurity-filter-false-positives-seven-day-safety-wall/)
in November 2026.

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

### Claude Code <a name="claude-code"></a>

_Anthropic's terminal-first agentic coding assistant with deep tool use and codebase awareness._

**We don't think any rival has a better model than Opus, and still Claude Code is not first. The reason is its maker: filters that stop ordinary work, and rules that get tighter. It also runs only Claude models and costs about twice as much per test run as Codex.**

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

Why it lost the first place: its safety filter against copying the
model's reasoning also hits ordinary coding work. Users have filed more
than 160 issues about it on Claude Code's own GitHub, and
[some](https://github.com/anthropics/claude-code/issues/105002) were
closed as "not planned". In December 2026 Anthropic also
[blocked its newest Opus from pretraining research](https://explainx.ai/blog/mit-no-claude-license-mitnc-startlux-ant-group-inclusionai-anthropic-what-it-means-december-2026),
and a few projects answered with a licence, "MIT + No Claude", that shuts
Anthropic out of their code. That licence does not stop you from using
Claude Code.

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

### Pi <a name="pi"></a>

_MIT-licensed minimal agent harness for the terminal (Earendil) — 15+ providers, local models, and everything else built as extensions; 1.0 shipped 2026-10-01._

**The cheapest per solved task, with any model you like, and the best loved by its users. It asks no permission before it acts, so run it in a container.**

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

### OpenCode <a name="opencode"></a>

_MIT-licensed, provider-agnostic coding agent for the terminal, with a desktop app and a web UI; OpenCode 2 is now the default install._

**The best open-source agent for switching between models and providers. It allows everything by default and has no sandbox.**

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

### Zed <a name="zed"></a>

_Fast open-source code editor with its own agent, which also runs Claude, Codex, OpenCode and other agents side by side._

**The best editor for people who still write code themselves: fast, open source, and any agent runs inside it.**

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

### Grok Build (formerly Cursor) <a name="cursor"></a>

_The AI code editor known as Cursor until 2026-11-30 — desktop app with an Agents Window and an IDE, cloud agents, and a terminal companion._

**The best editor when the AI does most of the work, with the best tab completion. Costs add up, and some users left after the rename from Cursor.**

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

### GitHub Copilot <a name="github-copilot"></a>

_GitHub's native AI coding assistant with chat, autocomplete, and agent mode across major IDEs._

**The best choice inside a company that lives in GitHub. It leads Terminal-Bench 4.1 with Copilot Fusion, yet experienced users rate it lowest of the big ones: try it before you pay for a team.**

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

## Programs that run several agents

They bring the agents you already use into one window and let several work at once. Not in the matrix above, because the model and most of the behaviour come from the agent you run in them.

### Orca <a name="orca"></a>

_Open-source desktop app that runs Claude Code, Codex and other agents side by side, each in its own git worktree._

**The best way to run many agents at once if you like the terminal: the widest choice of agents, one git worktree per task.**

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

**The best way to run many agents if you prefer a clean chat window, on the desktop, the web and your phone.**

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