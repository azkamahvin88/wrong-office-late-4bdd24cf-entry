"""Deterministic one-line entry for make.fun competition u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf."""

ENTRY = "Sorry I'm late: I queued at the wrong office, got promoted, and had to resign first."

LIMIT = 140


def validate(entry: str) -> None:
    assert entry.strip() == entry and entry, 'entry must be non-empty, unpadded'
    assert '\n' not in entry, 'entry must be one line'
    assert 1 <= len(entry) <= LIMIT, f'entry length {len(entry)} outside 1-{LIMIT}'


def main() -> None:
    validate(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
