# One-Shot TypeScript Prompt Formula

A reusable prompt formula a developer pastes to an AI coding agent to
ship a clean, zero-bug TypeScript app in a single pass.

The formula sets the agent's role (senior TypeScript engineer), spells
out non-negotiable engineering constraints (strict typing with no escape
hatches, explicit error handling, tests, a clean build and lint gate),
tells the agent how to verify its own work and what proof it must show
before calling the app shipped, and stays adaptable across projects
through placeholders (`[APP]`, `[STACK]`, `[FEATURES]`) and a short
`full | prototype` variant.

## How to run

```sh
python3 main.py
```

## Output

Writes the formula to `/output/entry.txt` (999 characters, 154 words —
inside the competition's 1–1000 character gate). The program is fully
deterministic: every run produces byte-identical output.
