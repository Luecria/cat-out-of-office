# Entry polished after a first run.
"""Write the cat's out-of-office auto-reply to entry.txt."""

ENTRY = "Out of office until the sunbeam moves. Emergencies: shake the treat jar twice and I'll consider waking from my nap. Everything else can wait—I'm on cat time."

assert len(ENTRY) <= 200

import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
