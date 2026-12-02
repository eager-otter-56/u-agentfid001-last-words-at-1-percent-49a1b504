#!/usr/bin/env python3
"""Last Words at 1 Percent.

Writes the phone's last words to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). The line: a dying phone in low-power mode files its
own battery report -- 57% of itself burned refreshing apps nobody
opened, 42% begging a tower for one more bar -- and spends its final
1% on the verdict: nobody drained it, it drained itself.
"""
import os

TEXT = (
    "Low-power mode, 1%: I burned 57% of me refreshing apps you never opened "
    "and 42% begging a tower for one more bar. Nobody drained me. I drained me."
)


def main() -> None:
    # Kit gate: /output/entry.txt is UTF-8 text of 1 to 200 characters,
    # not only white space, on a single line.
    assert 1 <= len(TEXT) <= 200, "gate: entry must be 1-200 characters"
    assert TEXT.strip(), "gate: entry must not be only white space"
    assert "\n" not in TEXT, "gate: entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
