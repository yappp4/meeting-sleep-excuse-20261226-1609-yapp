# SPDX-License-Identifier: MIT
"""Write one funny excuse for dozing off in a meeting."""

import os

LINE = (
    "Sorry, my eyelids took a 4-minute union break, stayed 11, "
    "and slide 47 just became my performance review."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
