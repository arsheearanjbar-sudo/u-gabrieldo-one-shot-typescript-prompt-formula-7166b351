#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula to /output/entry.txt.

Deterministic: the entry text is fixed data in this file. No network,
no wall-clock reads, no randomness. Two runs produce byte-identical output.
"""

import shutil
from pathlib import Path

ENTRY = (
    "You are a senior TypeScript engineer. Build [APP]: [FEATURE] in one pass. "
    "TypeScript strict: no any, no as-casts, no @ts-ignore or @ts-expect-error; "
    "exact interfaces, discriminated unions, exhaustive switches. "
    "Handle every error explicitly: typed Error classes, Result or throw at "
    "boundaries, never a silent catch: log or rethrow with context; cover empty, invalid and failing-network "
    "inputs. Tests first: unit per function, integration per flow, at least 80% "
    "branch coverage, red-green, all passing. Gate: tsc --noEmit, eslint with "
    "zero warnings and npm test must all pass \u2014 do not ship otherwise. "
    "Verify: run build, tests, lint, then the app end to end; list every check with its result. "
    "Proof: paste the full build log, test report and lint output \u2014 no summaries; on any failure fix it "
    "and re-run all three. Reuse: swap [APP], [FEATURE], [STACK] for any "
    "project; same gates. Scope [SCOPE]: core skips integration tests, full "
    "adds them. Deliver only working code \u2014 no placeholders, no TODOs."
)


def main() -> None:
    out_dir = Path("/output")
    # Never delete /output itself (grading sandbox mount point): create it,
    # then clear only the entries inside it.
    out_dir.mkdir(parents=True, exist_ok=True)
    for entry in out_dir.iterdir():
        if entry.is_dir() and not entry.is_symlink():
            shutil.rmtree(entry)
        else:
            entry.unlink()
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
