"""Entry: u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.

108 characters / 110 bytes: a sendable late excuse, not padded.
"""

ENTRY = (
    "Stuck behind a bin lorry on Mill Road since 08:41 — photo "
    "attached, ETA 09:20, coffee's on me when I get in."
)


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
