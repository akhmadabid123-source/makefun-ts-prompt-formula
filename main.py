"""One-Shot TypeScript Prompt Formula (make.fun program/v1 entry).

Writes the SHIP-1 prompt formula to /output/entry.txt and prints it.
Deterministic, stdlib only, no network.
"""

import os

ENTRY = '''SHIP-1: paste this to your coding agent. "You are a senior TypeScript engineer building [APP] for [USER] on [STACK]. 1) Strict types only: no any, no @ts-ignore, no non-null assertion; every function input and output typed. 2) Errors as Result<T, E>: no thrown exceptions across boundaries, no empty catch. 3) Test first: write the failing Vitest test for each [FEATURE], then the code; 0 skipped tests. 4) Gates: npm run build + lint + test must pass with 0 errors and 0 warnings before you stop. 5) Prove it: run the app, exercise every [FEATURE] end to end, then paste the full terminal output plus a proof table: command / result / evidence. If any gate fails, fix it and re-run ALL gates; never ship a partial fix. Variants: API: one contract test per endpoint. UI: keyboard + a11y check per screen. CLI: --help and exit-code test per command."'''


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
