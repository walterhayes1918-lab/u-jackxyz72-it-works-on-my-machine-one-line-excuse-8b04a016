import os

# One-line excuse: the differing thing is named, production is the watcher.
LINE = (
    "It works on my machine because the database is just a JSON file "
    "named final_FINAL_v7.json on my Desktop, and production was never invited."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
