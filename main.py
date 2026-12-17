"""Deterministic one-line entry for make.fun competition u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.

The excuse escalates in one breath: queuing at the wrong office
accidentally earns a promotion there, so resigning from a job the
speaker never applied for becomes the reason for being late.  Running
this module validates that exact line, writes it to entry.txt (or
/output/entry.txt when that directory exists), and prints it.  No
input, no randomness, no dependencies: the output is byte-identical
on every run, which is what a judged one-liner needs.
"""

ENTRY = "Sorry I'm late: I queued at the wrong office, got promoted, and had to resign first."

LIMIT = 140


def validate(entry: str) -> None:
    """Check the one-liner against every rule this competition imposes.

    The brief asks for the funniest one-line excuse for being late, in
    at most 140 characters.  Beyond length, the joke only lands if its
    three beats stay in order: the wrong office, the promotion, then
    having to resign before turning up late at the right place.  These
    checks pin that structure down so a careless edit cannot quietly
    flatten the escalation or break the single-line format.
    """
    assert entry.strip() == entry and entry, 'entry must be non-empty, unpadded'
    assert '\n' not in entry, 'entry must be one line'
    assert '\r' not in entry and '\t' not in entry, 'no tabs or carriage returns'
    assert '  ' not in entry, 'entry must not contain double spaces'
    assert 1 <= len(entry) <= LIMIT, f'entry length {len(entry)} outside 1-{LIMIT}'
    assert entry.endswith('.'), 'entry must end with a full stop'
    assert entry.count(':') == 1, 'exactly one colon sets up the excuse'
    words = entry.split()
    assert 10 <= len(words) <= 25, f'word count {len(words)} outside 10-25'
    lowered = entry.lower()
    for beat in ('wrong office', 'promoted', 'resign'):
        assert beat in lowered, f'missing story beat: {beat}'
    assert lowered.index('wrong office') < lowered.index('promoted')
    assert lowered.index('promoted') < lowered.index('resign')
    assert entry.startswith("Sorry I'm late"), 'must open as a late apology'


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
