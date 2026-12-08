#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula to /output/entry.txt: the text a
developer pastes to an AI coding agent to ship a clean, zero-bug
TypeScript app in a single pass.

Deterministic: the output is a fixed string, so every run produces
byte-identical output. The formula is kept under the competition's
1000-character gate (999 characters including the trailing newline).
"""

import os

FORMULA = """ROLE: You are a senior TypeScript engineer shipping production code in one pass. Build [APP] on [STACK] with features [FEATURES].
NON-NEGOTIABLE: strict TypeScript (strict, noImplicitAny). No `any`, `as any`, `@ts-ignore`, `@ts-expect-error`, or eslint-disable comments. Every exported function has explicit parameter and return types. Model data with discriminated unions and readonly types. Handle every failure: validate inputs at each boundary, return typed errors (Result<T, E>), never throw uncaught, never swallow errors. No TODOs, stubs, or placeholder code.
VERIFY BEFORE SHIPPING: run `tsc --noEmit`, `npm run lint`, `npm test` — tests cover every branch and error path. Then re-read each file for logic bugs. PROOF: paste full outputs of all three commands plus the file list. If any gate fails, fix it and re-run all three. Never weaken a gate to pass it; never claim done with a failing gate.
VARIANTS: [MODE: full | prototype] — prototype may skip tests, never the build or lint gate.
"""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)
    print(f"Wrote {path}: {len(FORMULA)} characters, {len(FORMULA.split())} words")


if __name__ == "__main__":
    main()
