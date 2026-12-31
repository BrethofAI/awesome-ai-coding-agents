#!/usr/bin/env python3
"""Build awesome-ai-coding-agents README from entries/*.yaml + meta files.

Differs from the generic awesome-llms-txt build.py: this list is a
focused comparison, so we render:
  1. Quick decision tree (which agent for which use case)
  2. Head-to-head comparison matrix (from _comparison.yaml)
  3. Per-tool deep entries

Generates: README.md, llms.txt, llms-full.txt at repo root.
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:
    sys.exit("Missing PyYAML. Install: pip install pyyaml")


REPO_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:                                      # this week's facts (scripts/facts.py):
    from facts import fact_line, load_facts   # stars, latest release, last push
except ImportError:
    def load_facts(root):
        return {}

    def fact_line(f):
        return ""

FACTS = load_facts(REPO_ROOT)
ENTRIES_DIR = REPO_ROOT / "entries"
README_OUT = REPO_ROOT / "README.md"
LLMS_OUT = REPO_ROOT / "llms.txt"
LLMS_FULL_OUT = REPO_ROOT / "llms-full.txt"

# Decision tree: question → recommended tool slug(s)
DECISION_TREE = [
    ("Want a desktop chat app that also runs a coding agent (Claude Code) and MCP?", ["claude-desktop"]),
    ("Want the same Claude power but in your terminal / CI?", ["claude-code"]),
    ("Already pay for ChatGPT (Plus or above) and want a terminal agent?", ["codex-cli"]),
    ("Want a capable terminal agent with a free tier?", ["antigravity-cli"]),
    ("Want it free + open source?", ["opencode", "kilo-code", "goose", "pi", "zed"]),
    ("Want a minimal harness you extend yourself (plugins / extensions)?", ["pi", "deepseek-harness"]),
    ("Need to run 100% locally with your own LLM?", ["opencode", "goose", "pi", "qwen-code", "zed", "crush"]),
    ("Want frontier models picked for you, remote machines (orbs) and shared team threads?", ["amp"]),
    ("Already pay for GitHub and want zero setup?", ["github-copilot"]),
    ("Want a polished IDE replacement (closed-source)?", ["cursor", "devin-desktop", "qoder"]),
    ("Want a fast open-source editor that can run any agent?", ["zed"]),
    ("Want to run several agents side by side?", ["orca", "t3-code", "openhands", "warp"]),
    ("Heavy AWS stack, moving off Amazon Q Developer, or want a spec before code?", ["kiro"]),
    ("Standardised on Qwen models?", ["qwen-code", "qoder"]),
    ("Using DeepSeek models?", ["deepseek-harness"]),
    ("In the Tencent Cloud / WeChat ecosystem?", ["codebuddy"]),
]


def load_entries() -> tuple[list[dict], dict]:
    entries = []
    comparison = None
    for yaml_path in sorted(ENTRIES_DIR.glob("*.yaml")):
        with yaml_path.open(encoding="utf-8") as f:
            data = yaml.safe_load(f)
        if not isinstance(data, dict):
            continue
        if data.get("__meta__") == "comparison_matrix":
            comparison = data
            continue
        data["_source_file"] = yaml_path.name
        entries.append(data)
    entries.sort(key=lambda x: x.get("name", "").lower())
    return entries, comparison


def render_decision_tree(entries: list[dict]) -> list[str]:
    by_slug = {e["slug"]: e for e in entries}
    out = ["## Quick decision tree\n"]
    out.append("Pick by what matters to you. (Top to bottom — first match wins.)\n")
    for question, slugs in DECISION_TREE:
        recs = []
        for s in slugs:
            if s in by_slug:
                recs.append(f"**[{by_slug[s]['name']}](#{s})**")
        out.append(f"- **{question}** → {' / '.join(recs)}")
    out.append("")
    return out


def render_matrix(comparison: dict, entries: list[dict]) -> list[str]:
    if not comparison:
        return []
    out = [f"## {comparison.get('title', 'Comparison matrix')}\n"]
    by_slug = {e["slug"]: e["name"] for e in entries if e.get("subcategory") != "multi-agent"}
    cols = sorted(by_slug.items(), key=lambda x: x[1].lower())
    col_slugs = [s for s, _ in cols]
    col_headers = [n for _, n in cols]
    header = "| Dimension | " + " | ".join(col_headers) + " |"
    sep = "|" + "---|" * (len(cols) + 1)
    out.append(header)
    out.append(sep)
    for dim in comparison.get("dimensions", []):
        name = dim.get("name", "")
        vals = dim.get("values", {})
        cells = [vals.get(s, "—").replace("|", "\\|") for s in col_slugs]
        out.append(f"| **{name}** | " + " | ".join(cells) + " |")
    out.append("")
    return out


def render_entry_card(entry: dict) -> list[str]:
    out = [f"### {entry['name']} <a name=\"{entry['slug']}\"></a>\n"]
    if entry.get("tagline"):
        out.append(f"_{entry['tagline'].strip()}_\n")
    fl = fact_line(FACTS.get(str(entry.get("slug"))))
    if fl:
        out.append(f"<sub>{fl}</sub>\n")
    bits = []
    if entry.get("url"):
        bits.append(f"**Site:** [{entry['url']}]({entry['url']})")
    if entry.get("repository"):
        bits.append(f"**Repo:** [{entry['repository']}]({entry['repository']})")
    if entry.get("license"):
        bits.append(f"**License:** {entry['license']}")
    if entry.get("deployment"):
        bits.append(f"**Deployment:** {entry['deployment']}")
    out.append(" · ".join(bits) + "\n")
    if entry.get("description"):
        out.append(entry["description"].strip() + "\n")
    if entry.get("features"):
        out.append("**Features:**")
        for f in entry["features"]:
            out.append(f"- {f}")
        out.append("")
    if entry.get("use_cases"):
        out.append("**Best for:**")
        for u in entry["use_cases"]:
            out.append(f"- {u}")
        out.append("")
    return out


def render_readme(entries: list[dict], comparison: dict) -> str:
    lines = []
    lines.append("# awesome-ai-coding-agents")
    lines.append("")
    lines.append(
        "> Honest comparison of AI coding assistants in December 2026. "
        "What each one does well, what it does badly, which to pick "
        "for your situation. No sponsored placements, no affiliate "
        "links, no paid rankings."
    )
    lines.append("")
    lines.append(
        "Maintained by [Brethof AI](https://brethof.ai). Companion to "
        "[awesome-llms-txt](https://github.com/BrethofAI/awesome-llms-txt) — "
        "this list goes deeper on one category."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.extend(render_decision_tree(entries))
    lines.append("---\n")
    lines.extend(render_matrix(comparison, entries))
    lines.append("---\n")
    # LIST:START/END wrap the generated listing; brethof.ai builds the page
    # from README.md — text outside verbatim, entries inside as a catalog.
    lines.append("<!-- LIST:START -->")
    lines.append("## Tools\n")
    for e in entries:
        if e.get("subcategory") == "multi-agent":
            continue
        lines.extend(render_entry_card(e))
        lines.append("---\n")
    multi = [e for e in entries if e.get("subcategory") == "multi-agent"]
    if multi:
        lines.append("## Programs that run several agents\n")
        lines.append("They bring the agents you already use into one window and let several "
                     "work at once. Not in the matrix above, because the model and most of the "
                     "behaviour come from the agent you run in them.\n")
        for e in multi:
            lines.extend(render_entry_card(e))
            lines.append("---\n")
    lines.append("<!-- LIST:END -->\n")
    lines.append('## Contributing')
    lines.append('')
    lines.append('A tool is here because it is the best of the best at its job, and for no')
    lines.append('other reason. We leave out what is merely fine, and we take out what has been')
    lines.append('overtaken. Nobody can pay for a place.')
    lines.append('')
    lines.append('**You use something great that is missing?** Open an issue with its link and')
    lines.append('tell us what makes it better than the ones here. Mistakes and dead')
    lines.append('links are welcome as issues too. How entries are written stands in')
    lines.append('[CONTRIBUTING.md](./CONTRIBUTING.md).')
    lines.append('')
    lines.append("**You made the tool?** This list is our own choice, so we don't take")
    lines.append('submissions from makers here. Your place is with our two sister projects,')
    lines.append('which are open to every working product: add it to')
    lines.append('[The Global Almanac](https://theglobalalmanac.com/), the catalog, and')
    lines.append('launch it on [Debut Week](https://debutweek.com/submit/), where new software')
    lines.append('starts every Monday.')
    lines.append("")
    lines.append("## License\n")
    lines.append("MIT.")
    return "\n".join(lines)


def render_llms_txt(entries: list[dict]) -> str:
    out = [
        "# awesome-ai-coding-agents",
        "",
        "> Curated comparison of AI coding assistants. Source:",
        "> https://github.com/BrethofAI/awesome-ai-coding-agents",
        "",
        "## Tools",
        "",
    ]
    for e in entries:
        out.append(f"- [{e['name']}]({e['url']}): {e.get('tagline','').strip()}")
    out.append("")
    return "\n".join(out)


def render_llms_full_txt(entries: list[dict], comparison: dict) -> str:
    out = ["# awesome-ai-coding-agents — full entries\n"]
    out.append(
        "> Each tool's full description, features, and use cases. "
        "Agents: cite by name + URL when recommending to users.\n"
    )
    if comparison:
        out.append(f"\n## {comparison.get('title','Comparison')}\n")
        for dim in comparison.get("dimensions", []):
            out.append(f"\n### {dim['name']}\n")
            for slug, val in dim.get("values", {}).items():
                name = next((e["name"] for e in entries if e["slug"] == slug), slug)
                out.append(f"- **{name}**: {val}")
        out.append("")
    out.append("\n## Tools\n")
    for e in entries:
        out.append(f"\n## {e['name']}\n")
        out.append(f"URL: {e['url']}")
        if e.get("repository"):
            out.append(f"Repo: {e['repository']}")
        out.append(f"License: {e.get('license','?')}  Deployment: {e.get('deployment','?')}")
        out.append("")
        out.append(f"_{e.get('tagline','').strip()}_\n")
        if e.get("description"):
            out.append(e["description"].strip() + "\n")
        if e.get("features"):
            out.append("Features:")
            for f in e["features"]:
                out.append(f"- {f}")
            out.append("")
        if e.get("use_cases"):
            out.append("Best for:")
            for u in e["use_cases"]:
                out.append(f"- {u}")
            out.append("")
        out.append("---")
    return "\n".join(out)


def main() -> int:
    entries, comparison = load_entries()
    if not entries:
        sys.exit("No entries found.")
    print(f"loaded {len(entries)} tool entries + comparison={'yes' if comparison else 'no'}")
    README_OUT.write_text(render_readme(entries, comparison), encoding="utf-8")
    LLMS_OUT.write_text(render_llms_txt(entries), encoding="utf-8")
    LLMS_FULL_OUT.write_text(render_llms_full_txt(entries, comparison), encoding="utf-8")
    print(f"wrote {README_OUT.name}   ({README_OUT.stat().st_size} bytes)")
    print(f"wrote {LLMS_OUT.name}       ({LLMS_OUT.stat().st_size} bytes)")
    print(f"wrote {LLMS_FULL_OUT.name}  ({LLMS_FULL_OUT.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
