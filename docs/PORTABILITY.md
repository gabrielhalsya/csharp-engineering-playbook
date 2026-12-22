# Portability and Agent Compatibility

**Research checked:** 2026-12-22. Product behavior and discovery paths can change; re-check the linked official documentation before relying on a path in a new release.

## The important distinction

There is no file format that makes instructions automatically executable by every LLM or agent. This repository targets the open **Agent Skills** convention: a directory containing a `SKILL.md` file with YAML frontmatter (`name` and `description`) and optional supporting files. A compatible host discovers the directory, presents its description to the model, and loads the instructions/resources when activated.

This gives format-level portability, not universal runtime compatibility. A model API that has no skill loader will not discover this repository by itself. It needs an application/agent wrapper to read the files and inject the relevant instructions, or a human must attach/paste the content into the model context.

## Portable authoring rules used here

- Keep the root skill's frontmatter to standard fields: `name`, `description`; do not depend on vendor-only metadata for core behavior.
- Use a lowercase kebab-case skill directory/name and keep them aligned.
- Keep instructions in Markdown and supporting content in ordinary relative files.
- Refer to supporting files with paths relative to the skill root.
- Avoid vendor-specific tool names, prompt variables, shell macros, hooks, or permission metadata in shared instructions.
- Explain tool operations generically (inspect files, search, edit, build, test) and let the host map them to its tools.
- Use progressive disclosure: concise entry point, focused modules, and examples loaded only when needed.
- Treat instructions as guidance, not a security boundary or deterministic enforcement mechanism.

## Known host discovery paths

The table records documented project-level paths. Product surfaces and versions can differ, so this is not a promise that every listed product surface supports every feature identically.

| Host | Documented project path(s) | Notes |
|---|---|---|
| OpenAI Codex | `.agents/skills/` | Uses Agent Skills; explicit invocation and automatic selection behavior depend on the Codex surface/version. |
| OpenCode | `.agents/skills/`, `.opencode/skills/`; also recognizes `.claude/skills/` | Directory-based skill discovery; ID is derived from path, so keep folder name unique. |
| Gemini CLI | `.agents/skills/`, `.gemini/skills/` | Supports workspace skills and progressive activation; workspace trust may be required. |
| Claude Code | `.claude/skills/` | Uses directory-based skills and supports additional Claude-specific features; this package intentionally avoids relying on those extensions. |
| Cursor | `.cursor/skills/` | Check current Cursor documentation for aliases and supported legacy paths. |
| GitHub Copilot | `.agents/skills/`, `.github/skills/`, `.claude/skills/` | Availability depends on Copilot surface (IDE, CLI, cloud agent, review) and current product rollout. |
| VS Code Agent Skills | Uses the selected agent's supported skill directory; documented examples include Copilot `.github/skills/`, Claude `.claude/skills/`, and Codex `.agents/skills/` | VS Code's supported paths depend on the selected agent/harness. |

For each host, copy the entire `principal-dotnet-engineering` directory into one supported skill root. Do not flatten the files: relative references are part of the package.

## Non-native LLMs and custom agents

For an API or model that does not implement Agent Skills:

1. Store this repository with your application or agent runtime.
2. At task start, read `SKILL.md` and provide it as the system/developer instruction or equivalent high-priority context.
3. Have the wrapper resolve and read only the referenced focused skill files relevant to the task.
4. Make the files available to the model through the host's file-reading/tool mechanism, or include the selected text in context.
5. Do not claim that the model has filesystem, shell, build, test, or network capability unless the wrapper actually provides those tools.
6. Keep tool permissions and approval policies in the host runtime; do not treat text instructions as access control.

If the model only accepts a single prompt and cannot access files, concatenate the root `SKILL.md` and the relevant focused module(s) into the prompt. Do not send every module for every task unless context size permits and the task genuinely needs them.

## Verification protocol for a new host

A host should be considered verified only after all of these checks pass:

1. The host discovers `principal-dotnet-engineering` from the documented directory.
2. The host can load the root `SKILL.md` and at least one referenced module.
3. The host can resolve a relative example path from the skill root.
4. A representative task causes the agent to inspect the repository before suggesting framework/package-specific code.
5. The agent reports only build/test commands that it actually executed and their actual outcomes.

Record host name, version, operating system, skill path, model, and test date when running this protocol. This repository does not claim these tests have been run for every host/model combination.

## Official documentation

- Agent Skills specification and format: <https://agentskills.io/specification>
- Agent Skills project and rationale: <https://github.com/agentskills/agentskills>
- OpenAI/Codex skill authoring: <https://developers.openai.com/codex/skills/>
- OpenCode skills: <https://opencode.ai/docs/skills>
- Claude Code skills: <https://code.claude.com/docs/en/skills>
- Cursor Agent Skills: <https://docs.cursor.com/context/skills>
- GitHub Copilot Agent Skills: <https://docs.github.com/en/copilot/concepts/customizations/agent-skills>
- Gemini CLI Agent Skills: <https://geminicli.com/docs/cli/skills/>
- VS Code Agent Skills reference: <https://code.visualstudio.com/docs/agents/reference/agent-skills-reference>
