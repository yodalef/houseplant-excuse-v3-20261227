import os

ENTRY = (
    "I survived your breakup playlist, your sourdough era and a winter above "
    "the radiator, but your holiday note 'back Sunday, probably' was not a "
    "watering schedule, it was a threat with a tan."
)
LIMIT = 200


def main():
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
