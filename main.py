"""Birthday Excuse: belated, sincere, and only slightly ridiculous."""
import os

# A calendar reminder walked into a nap and never came back.
CONFESSION = "I remembered your birthday in the shower,"
COMPLICATION = "sang the whole song to the shampoo bottle,"
RESCUE = "then dried off and somehow archived the celebration."

def build_birthday_excuse():
    """Turn the shower concert into one apologetic line."""
    return " ".join((CONFESSION, COMPLICATION, RESCUE))


def deliver_birthday_excuse():
    """Save the excuse for the bounty runner."""
    line = build_birthday_excuse()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(line + "\n")
    print(line)


if __name__ == "__main__":
    deliver_birthday_excuse()
# Final note: cake is still an excellent apology translator.
