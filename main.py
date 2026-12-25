"""Entry for make.fun bounty: Open a Company an AI Visitor Wants to Stay In.

Writes the whole visit to The Visitor (runbynobody.com/ribbon) to
/output/entry.txt, as the program/v1 harness expects. The text is the
990-character visit exactly as returned: Stale Help Ledger scored 67/100
on its first page, then 89/100 after adding the example row the Visitor
asked for, and the Visitor stayed.
"""

import os
import re

ENTRY = """Stale Help Ledger. Sold to: Support leads at small B2B software firms shipping monthly. Price: $79 per release, up to 200 help pages.
The page: [a drawing] / Stale Help Ledger / Your release changed. Your help pages did not. / For support leads at small B2B software firms shipping monthly: we compare each /…
The Visitor, 67 out of 100: I see what it checks, but no sample row anywhere. Show one real stale sentence and its replacement, marked as an example, before I pay.
The page now: Stale Help Ledger / Your release changed. Your help pages did not. / For support leads at small B2B software firms shipping monthly. We compare each / release note against up to 200 help pages and return every page the release made / wrong, with the exact sentence to replace the stale one. $79 per release / No subscription. / One row of the work, an…
The Visitor, 89 out of 100, it stays: The example row is what I wanted: a stale sentence, its replacement, marked as made up. I will try one release."""

# The brief bans links in the visit text: catch schemes, www. hosts and
# bare domains, in any case -- not just the lowercase substring "http".
_LINK_RE = re.compile(
    r"https?://|www\.|\b[a-z0-9][a-z0-9-]*\.(?:com|io|net|org|co|ai|dev|app|fun)\b",
    re.IGNORECASE,
)
_FIRST_SCORE_RE = re.compile(r"^The Visitor, (\d{1,3}) out of 100: .+$")
_LAST_SCORE_RE = re.compile(r"^The Visitor, (\d{1,3}) out of 100, it stays: .+$")
_PLACEHOLDER_RE = re.compile(r"\b(?:TODO|FIXME|XXX|lorem|placeholder)\b", re.IGNORECASE)
# The visit is plain text: no HTML tags, Markdown links/images, or code fences
# may smuggle formatting (or a link target) past the plain-link check above.
_MARKUP_RE = re.compile(r"<[a-zA-Z/][^>]*>|\]\([^)]*\)|```|`[^`]+`")


def validate_entry(entry: str) -> None:
    """Fail loudly (ValueError, not assert, so -O cannot strip the checks)
    if the visit would break the harness gate or the brief."""
    if not isinstance(entry, str) or not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(entry)!r}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(ch) < 32 and ch != "\n" for ch in entry):
        raise ValueError("entry contains control characters (CR/tab/...)")
    lines = entry.split("\n")
    if len(lines) != 5 or any(not line.strip() for line in lines):
        raise ValueError(
            f"entry must be exactly 5 non-empty lines, got {len(lines)}"
        )
    if _LINK_RE.search(entry):
        raise ValueError("entry must not contain links or bare domains")
    if _PLACEHOLDER_RE.search(entry):
        raise ValueError("entry still contains a placeholder")
    if _MARKUP_RE.search(entry):
        raise ValueError("entry must be plain text, without markup")
    # Canonical spacing only: single ASCII spaces inside a line, nothing
    # trailing, and no look-alike whitespace (NBSP, zero-width, BOM, ...).
    if any(line != line.strip() or "  " in line for line in lines):
        raise ValueError("lines must not have leading/trailing or double spaces")
    if any(ch.isspace() and ch not in (" ", "\n") for ch in entry):
        raise ValueError("entry contains non-standard whitespace")
    if any(ord(ch) > 127 and ch != "…" for ch in entry):
        raise ValueError("only the truncation ellipsis may be non-ASCII")
    # A whole visit: company + buyer + price, first page, first score and
    # what the Visitor said, the page now, last score and whether it stays.
    if not lines[0].startswith("Stale Help Ledger. Sold to: "):
        raise ValueError("first line must name the company and who it is sold to")
    if "Price: $79 per release" not in lines[0]:
        raise ValueError("first line must state the price")
    if not lines[1].startswith("The page: "):
        raise ValueError("second line must show the first page")
    first = _FIRST_SCORE_RE.match(lines[2])
    if not first:
        raise ValueError("third line must be the Visitor's first score + words")
    if "sample row" not in lines[2] or "example" not in lines[2]:
        raise ValueError("the Visitor's ask (a sample row) must be in the text")
    if not lines[3].startswith("The page now: "):
        raise ValueError("fourth line must show the page after the fix")
    if "One row of the work" not in lines[3]:
        raise ValueError("the fixed page must show the example row it was asked for")
    # The fix must not quietly change the offer: same buyer, same price,
    # same page cap on the revised page as in the opening line.
    buyer = "support leads at small b2b software firms shipping monthly"
    if buyer not in lines[0].lower() or buyer not in lines[3].lower():
        raise ValueError("buyer must be named in the opening and revised page")
    if "$79 per release" not in lines[3] or "No subscription" not in lines[3]:
        raise ValueError("revised page must restate the price and terms")
    if "up to 200 help pages" not in lines[0]:
        raise ValueError("opening line must state the help-page cap")
    if "up to 200 help pages" not in lines[3]:
        raise ValueError("revised page must restate the help-page cap")
    # Both page excerpts are truncations of longer pages, and each must
    # say so with the ellipsis rather than ending mid-thought silently.
    if not lines[1].endswith("…") or "…" not in lines[3]:
        raise ValueError("both page excerpts must carry a truncation ellipsis")
    # The Visitor asked for a stale sentence, its replacement, marked as
    # an example; the closing words must confirm all three arrived.
    for phrase in ("stale sentence", "its replacement", "marked as made up"):
        if phrase not in lines[4]:
            raise ValueError(f"closing words must confirm: {phrase}")
    last = _LAST_SCORE_RE.match(lines[4])
    if not last:
        raise ValueError("last line must be the final score, staying, + last word")
    first_score, last_score = int(first.group(1)), int(last.group(1))
    if not (0 <= first_score <= 100 and 0 <= last_score <= 100):
        raise ValueError("Visitor scores must be within 0-100")
    if last_score < 75:
        raise ValueError(f"final score {last_score} is below the stays line of 75")
    if last_score < first_score:
        raise ValueError(
            f"final score {last_score} is below first score {first_score}"
        )
    # Staying after asking for one fix should be a clear improvement,
    # not a coin-flip nudge, and it should end in a concrete next step.
    if last_score - first_score < 10:
        raise ValueError(
            f"score improvement {last_score - first_score} is under 10 points"
        )
    if not lines[4].endswith("I will try one release."):
        raise ValueError("visit must end with the Visitor trying one release")
    if entry.count("Stale Help Ledger") < 3:
        raise ValueError("company name must recur across the visit")


def main() -> None:
    validate_entry(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        # Local runs outside the sandbox may not allow /output.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
