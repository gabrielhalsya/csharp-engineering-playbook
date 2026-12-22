# Principal .NET Engineering Skills

A portable, modular engineering skill for AI coding agents working with modern C#, .NET, ASP.NET Core, Blazor, .NET MAUI, and .NET MAUI Blazor Hybrid.

> **Portability statement:** This repository follows the open Agent Skills directory and `SKILL.md` format. It is designed for agents that implement that format. It cannot force compatibility with every LLM, model API, IDE, or agent runtime. For systems without native Agent Skills support, use the prompt-only fallback in [`docs/PORTABILITY.md`](docs/PORTABILITY.md).

## What it does

The skill guides an AI coding agent through repository inspection, architectural decisions, implementation, testing, and reporting. It routes work to focused guidance instead of loading every reference for every task.

It covers:

- Modern C# and .NET engineering, compatibility, async, cancellation, and maintainability.
- Architecture, SOLID, dependency boundaries, and pragmatic pattern selection.
- ASP.NET Core APIs and backend reliability.
- Blazor Web Apps, components, forms, render modes, state, and authorization.
- Native .NET MAUI applications, MVVM, platform integration, lifecycle, and UI state.
- .NET MAUI Blazor Hybrid, including native/web boundaries and JavaScript interop.
- EF Core and Dapper data access, CRUD, transactions, security, testing, and delivery.

## Requirements

### For skill-compatible agents

- An AI coding agent/runtime that discovers Agent Skills from a directory containing `SKILL.md`.
- Permission for the agent to read the skill directory and its relative reference files.
- A project repository accessible to the agent.

### For .NET development tasks

The skill itself does not require a particular .NET SDK. The target project determines the required SDK, workloads, runtimes, platforms, and package versions. The agent must inspect `global.json`, solution/project files, target frameworks, installed SDKs, workloads, and package references before recommending or using version-specific APIs.

## Who it fits

- .NET developers and teams using AI coding agents for implementation, refactoring, reviews, testing, and architecture work.
- Projects using ASP.NET Core, Blazor Web Apps, .NET MAUI, or MAUI Blazor Hybrid.
- Teams that want shared, version-controlled engineering guidance in Git.
- Existing codebases where compatibility and established conventions must be preserved.

## Where it can be used

The same skill package is intended for Agent Skills-compatible products, subject to each product's documented discovery path and feature support. Examples include:

- OpenAI Codex and ChatGPT surfaces that support Agent Skills.
- Claude Code.
- OpenCode.
- Cursor.
- GitHub Copilot (including supported IDE/CLI/cloud-agent surfaces).
- Gemini CLI.
- Other runtimes that implement the Agent Skills format.

See [`docs/PORTABILITY.md`](docs/PORTABILITY.md) for known installation paths, limitations, and a prompt-only fallback for non-compatible runtimes.

## Install

1. Download or clone this repository.
2. Copy the entire repository folder (including `SKILL.md`, `skills/`, and `references/`) into the agent's skill discovery directory, using the folder name `principal-dotnet-engineering`.
3. Start or reload the agent session and verify that `principal-dotnet-engineering` appears in its skills list.
4. Ask the agent to inspect the project and explicitly invoke the skill for the first task.

Example project installation locations:

| Agent | Project skill directory |
|---|---|
| Codex | `.agents/skills/principal-dotnet-engineering/` |
| OpenCode | `.agents/skills/principal-dotnet-engineering/` or `.opencode/skills/principal-dotnet-engineering/` |
| Gemini CLI | `.agents/skills/principal-dotnet-engineering/` or `.gemini/skills/principal-dotnet-engineering/` |
| Claude Code | `.claude/skills/principal-dotnet-engineering/` |
| Cursor | `.cursor/skills/principal-dotnet-engineering/` (also check current `.agents/skills` support) |
| GitHub Copilot | `.agents/skills/`, `.github/skills/`, or `.claude/skills/`, depending on product surface |

These are project-level paths. Personal/global paths differ; consult the agent's current documentation. Do not put the repository itself at `.agents/skills/` without the `principal-dotnet-engineering/` directory.

## Use

Ask the agent to use `principal-dotnet-engineering` for a .NET task. For example:

> Use the principal-dotnet-engineering skill. Inspect this repository's SDK, target frameworks, packages, architecture, and conventions. Then implement the requested Blazor feature using the relevant focused guidance. Do not assume package versions or claim tests passed unless you run them.

The root `SKILL.md` is the entry point. Focused guidance is in `skills/core/` and `skills/frameworks/`. Examples and decision notes are in `references/`.

## Repository layout

```text
.
├── SKILL.md                  # Portable entry-point skill
├── skills/
│   ├── core/                 # Shared engineering guidance
│   └── frameworks/           # ASP.NET Core, Blazor, MAUI, Hybrid
├── references/               # Examples and decision guides
├── docs/                     # Compatibility and usage guidance
├── scripts/                  # Local validation utility
└── .github/workflows/        # GitHub Actions validation
```

## Validate before publishing

Run:

```bash
python scripts/validate_skills.py
```

The validator checks required frontmatter fields, portable skill names, directory/name alignment for discovered skill directories, and relative references to files. GitHub Actions runs the same check on pushes and pull requests.

## Scope and limitations

- Skills are instructions and reference material, not executable enforcement. Agent compliance depends on the model, runtime, context, permissions, and task.
- A skill cannot grant tools, filesystem access, network access, or permission to run commands.
- Native discovery and automatic activation depend on the host product. Non-compatible LLM APIs need a wrapper/agent integration or the prompt-only fallback.
- Examples are patterns, not guaranteed drop-in code. Always adapt them to the actual project and verify with its build and tests.
- The suite does not claim that generated code is production-ready without project-specific verification.

## Research basis

The portability design follows the Agent Skills open format and product documentation for skill discovery and progressive disclosure. A source list and product-specific caveats are maintained in [`docs/PORTABILITY.md`](docs/PORTABILITY.md).

## License

No license is currently declared. Before publishing publicly, choose a license and add its full text as `LICENSE`. Without a license, GitHub visibility does not automatically grant permission to reuse, modify, or redistribute the contents.
