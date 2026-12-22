# AI Coding Skill Authoring Guide

A useful coding skill is an operational specification, not a long essay or a pile of snippets.

## Recommended skill anatomy
1. **Frontmatter**: unique name and precise trigger description.
2. **When to use**: concrete task types and boundaries.
3. **Inspect first**: files, versions, configuration and constraints to examine.
4. **Decision rules**: when to choose an approach and when not to.
5. **Implementation workflow**: ordered, actionable steps.
6. **Preferred patterns**: focused examples with context and assumptions.
7. **Anti-patterns**: common failure modes and why they fail.
8. **Verification**: tests, build targets, security and operational checks.
9. **References**: links to deeper examples loaded only when needed.

## Writing rules
- Use imperative instructions: “Inspect X before choosing Y.”
- Prefer precise conditions over absolute slogans.
- Explain trade-offs and exceptions.
- Keep each skill focused on one coherent domain.
- Put long examples and reference material outside the main skill file.
- State target framework/package assumptions for examples.
- Label snippets as complete, illustrative or intentionally abbreviated.
- Never use fictional APIs or package versions. Verify against project metadata or authoritative documentation when version-specific correctness matters.
- Avoid duplicating the same rules across every skill; keep shared invariants in the root skill and link to them.
- Do not require a pattern merely because it is fashionable.

## Example quality rubric
A strong example answers: What problem does this solve? What assumptions does it make? Where does the code belong? What dependencies/contracts are required? How does it fail? How is it tested? What should be adapted?

## Skill validation
Create representative tasks for each skill, run the agent with and without the skill, and compare output. Check correctness, compatibility, security, completeness, token cost and unnecessary abstraction. Maintain regression prompts for common tasks. A skill is not proven effective just because it reads well.
