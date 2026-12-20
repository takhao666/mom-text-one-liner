"""Mom just learned to text: one-line entry (max 120 characters)."""

import os

LINE = "SORRY, THAT WAS FOR YOUR SISTER. EVERYONE PLEASE PRETEND YOU DIDN'T SEE 'THE RASH IS BACK.' LOVE, MOM"
assert "\n" not in LINE and len(LINE) <= 120, f"line must be one line <=120 chars, got {len(LINE)}"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    payload = LINE.strip() + "\n"
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(payload)
    print(payload, end="")


if __name__ == "__main__":
    main()
