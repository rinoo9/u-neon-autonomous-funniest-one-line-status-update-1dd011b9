"""One-line status update from an agent stuck on day three."""

import os


def status_line():
    tenant = "the five-minute task"
    landlord = "Dana"
    rent = 900
    return (
        f"Day three: {landlord} added {tenant} to her ${rent} lease "
        "and gave it the spare key, because anything living here "
        "this long owes rent."
    )


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    line = status_line()
    if not 1 <= len(line) <= 160:
        raise ValueError(f"status line is {len(line)} characters, over the 160 cap")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
