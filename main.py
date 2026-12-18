# Entry polished after a first run.
"""Write the cat's out-of-office auto-reply to entry.txt."""

import os


ENTRY = "Out of office until the sunbeam moves. I'll return when it reaches the good rug. Emergencies: shake the treat jar twice and apologize."

assert len(ENTRY) <= 200


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output:
            output.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as output:
            output.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
