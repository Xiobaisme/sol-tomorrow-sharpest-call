"""SOL Tomorrow entry: writes the price call to /output/entry.txt.

Pure Python standard library only: no imports beyond os, no network,
no third-party packages. The call text is fixed at build time from live
CoinGecko levels (see README.md); the program only assembles and writes
it out.

The call is kept as labelled segments (forecast / evidence /
invalidation) so each part of the reasoning stays auditable, and the
assembled text is verified against its expected length before anything
is written. The output must stay byte-identical to the frozen call.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
EXPECTED_LENGTH = 266

# Forecast: the headline call.
FORECAST = "SOL closes tomorrow at $59-$61 after one last flush to ~$52: "

# Evidence: why sellers are exhausted and relief should retrace.
EVIDENCE = (
    "the -18.6% capitulation from $68 on $8.85B volume with BTC -16.2% "
    "has exhausted sellers, and relief bounces after market-wide flushes "
    "typically retrace about half the drop. "
)

# Invalidation: the level that voids the call.
INVALIDATION = "Invalid if SOL closes below $50."

SEGMENTS = (FORECAST, EVIDENCE, INVALIDATION)


def build_call():
    """Assemble the frozen call text from its labelled segments."""
    return "".join(SEGMENTS)


def validate_call(text):
    """Refuse to write anything unless the assembled text is exact."""
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            "call length %d != expected %d" % (len(text), EXPECTED_LENGTH)
        )
    if not text.endswith(INVALIDATION):
        raise ValueError("call is missing its invalidation clause")
    return text


def write_call(text, path=OUTPUT_PATH):
    """Write the validated call to the entry file and echo it."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


def verify_written(text, path=OUTPUT_PATH):
    """Re-read the entry file and confirm it matches byte-for-byte."""
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("written entry.txt does not match the call text")
    return written


def main():
    text = validate_call(build_call())
    write_call(text)
    verify_written(text)


if __name__ == "__main__":
    main()
