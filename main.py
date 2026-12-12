"""One-line Yelp review from inside an instant-noodle packet."""

import os
from pathlib import Path

REVIEW = (
    "★★☆☆☆ One star for eight months past my expiry in a dark cupboard, "
    "one for the egg he added at 2:07am and calling my drowning in his "
    "never-descaled kettle 'self-care.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
