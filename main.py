#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), byte for byte, and verifies the write.
Deterministic: the same formula on every run.
"""
import hashlib
import os

FORMULA = (
    "Build [APP] in one pass. You are a senior TypeScript engineer \u2014 "
    "think before you write, there is no second pass. STRICT: every type "
    "explicit \u2014 no any, as, @ts-ignore, @ts-expect-error, !; if a type "
    "is hard, model it properly. ERRORS: values, not throws; every branch "
    "handled \u2014 empty, null, failure. TESTS: one per public function, "
    "written first, edge cases included. GATE: tsc --noEmit, lint, full "
    "tests \u2014 all green, zero warnings; rerun after every fix. PROOF: "
    "paste the green output. SHIPPED means typed, tested, green, proven "
    "\u2014 nothing else counts. VARIANTS: swap [APP]/[STACK]/[FEATURE]; "
    "quick mode keeps all rules, one smoke test per feature. No TODOs, no stubs."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    data = FORMULA.encode("utf-8")
    # Gate check (sealed scorer: UTF-8 text of 1 to 1000 characters, not
    # only whitespace). Fail loudly here rather than shipping an invalid entry.
    text = data.decode("utf-8")
    assert 1 <= len(text) <= 1000, f"formula is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "formula is only whitespace"
    # Atomic write: temp file in the same directory, then replace, so a
    # reader never sees a half-written entry. The grader's /output is a
    # mount the entry may write inside but not remove or rename itself.
    tmp_path = path + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(data)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "read-back mismatch"
    print(f"wrote {path}: {len(data)} bytes, md5 {hashlib.md5(data).hexdigest()}")


if __name__ == "__main__":
    main()
