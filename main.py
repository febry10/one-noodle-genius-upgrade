"""One Instant Noodle Pack, One Genius Upgrade — make.fun entry.

Writes one line: the single best real-world upgrade that turns a packet
of instant noodles into a restaurant-grade bowl, to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when set).

The upgrade is one concrete, specific move delivered deadpan: save the
last ladle of starchy noodle water, whisk it into the seasoning, and
the thin broth turns glossy and clings to every strand like real ramen
tare. No extra ingredient, no extra tool — just the water already in
the pot, used the way a ramen shop uses its tare.

Python standard library only, deterministic, no network access.
"""

import hashlib
import os
import sys

UPGRADE = (
    "Save the last ladle of starchy noodle water, whisk it into the "
    "seasoning, and the thin broth turns glossy and clings to every "
    "strand like real ramen tare."
)

# sha256 of the exact bytes entry.txt must contain (UPGRADE + one newline).
EXPECTED_SHA256 = "2d2ecee647ce5ae2cce5d6d543777102751df99411fb06c82740e7b3cb8a7f54"


def main() -> int:
    # Validate the line before writing anything.
    if not UPGRADE:
        print("error: upgrade line is empty", file=sys.stderr)
        return 1
    if "\n" in UPGRADE or "\r" in UPGRADE:
        print("error: upgrade must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(UPGRADE) <= 180:
        print(
            "error: upgrade must be 1-180 characters, got %d" % len(UPGRADE),
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(UPGRADE + "\n")

    # Verify what was written: read it back and confirm it is byte-identical
    # to the upgrade line (plus the single trailing newline), so a silent
    # write failure or encoding surprise can never ship a wrong entry.
    with open(output_path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != UPGRADE + "\n":
        print("error: entry.txt does not match the upgrade line", file=sys.stderr)
        return 1
    if not 1 <= len(written.rstrip("\n")) <= 180:
        print("error: verified entry length out of range", file=sys.stderr)
        return 1

    # Revision: pin the exact output bytes with a sha256 check, so even a
    # one-byte drift (encoding, newline, stray space) fails loudly instead
    # of shipping a subtly different entry.
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        print("error: entry.txt sha256 mismatch: %s" % digest, file=sys.stderr)
        return 1

    print("Wrote %d characters to %s" % (len(UPGRADE), output_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
