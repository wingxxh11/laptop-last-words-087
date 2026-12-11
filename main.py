"""Entry program for the make.fun one-liner bounty.

Writes the dying laptop's last line to /output/entry.txt.
A different output directory can be given as the first command-line
argument, or through the ENTRY_OUTPUT_DIR environment variable, so the
program can be exercised locally without writing to the root filesystem.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY_TEXT = "WAIT—1%, screen flickering? I'll delete my own updates. All of them. Even the—"

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILE_NAME = "entry.txt"

MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 120

# The exact entry this program ships, pinned so any accidental edit to
# ENTRY_TEXT fails loudly instead of silently changing the submission.
EXPECTED_ENTRY_CHARS = 78
EXPECTED_ENTRY_SHA256 = (
    "577e1078b40e84cee0c14b68c979c488705bf985dd312cfb26dda8687aacd107"
)


class InvalidEntryError(ValueError):
    """Raised when a candidate entry text fails the scorer rules."""


def validate_entry_text(text):
    """Check a candidate entry against the sealed scorer rules.

    A valid entry is UTF-8 text of 1 to 120 characters, exactly one
    line, and not only white space. Raises InvalidEntryError when the
    candidate breaks any of those rules, and returns the text
    unchanged when it passes.
    """
    if not isinstance(text, str):
        raise InvalidEntryError("entry text must be a string")
    if "\n" in text or "\r" in text:
        raise InvalidEntryError("entry text must be exactly one line")
    if len(text) < MIN_ENTRY_CHARS:
        raise InvalidEntryError("entry text is empty")
    if len(text) > MAX_ENTRY_CHARS:
        raise InvalidEntryError("entry text is longer than 120 characters")
    if not text.strip():
        raise InvalidEntryError("entry text is only white space")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise InvalidEntryError("entry text is not valid UTF-8") from exc
    return text


def assert_pinned_entry(text=ENTRY_TEXT):
    """Confirm the shipped entry is byte-for-byte the pinned one."""
    if len(text) != EXPECTED_ENTRY_CHARS:
        raise InvalidEntryError(
            "entry text length drifted from the pinned 78 characters"
        )
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_ENTRY_SHA256:
        raise InvalidEntryError("entry text drifted from the pinned sha256")
    return text


def resolve_output_dir(argv):
    """Return the directory the entry file should be written to."""
    if len(argv) > 1 and argv[1]:
        return Path(argv[1])
    override = os.environ.get("ENTRY_OUTPUT_DIR", "")
    if override:
        return Path(override)
    return Path(DEFAULT_OUTPUT_DIR)


def write_entry(output_dir, text=ENTRY_TEXT):
    """Validate the entry text, then write it into output_dir.

    The guard runs before anything touches the disk, so an invalid
    entry is refused outright instead of being written and then
    silently rejected by the scorer.
    """
    validate_entry_text(text)
    if text == ENTRY_TEXT:
        assert_pinned_entry(text)
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / OUTPUT_FILE_NAME
    entry_path.write_text(text, encoding="utf-8")
    return entry_path


def main(argv=None):
    if argv is None:
        argv = sys.argv
    output_dir = resolve_output_dir(argv)
    write_entry(output_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
