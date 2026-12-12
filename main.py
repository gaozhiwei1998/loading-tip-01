"""Entry for make.fun competition u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.

Writes one real-life loading-screen tip to /output/entry.txt (gate: 25 words).

Why this line: loading tips pretend to help while you wait, so the
tip for adulthood should do the same. Being copied on emails by
mistake is the quiet tax of every office job. Pressing nothing is
genuinely good advice in most meetings. Nodding slowly buys time
without committing to anything. And the meeting really will end,
which is the only promise a loading screen ever keeps. The voice
stays second person, short and a little fake-helpful throughout.
"""
import os

LINE = "Tip: adulthood is mostly answering emails you were copied on by mistake; press nothing, nod slowly, and the meeting will eventually end."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if len(text.split()) > 25:
        raise ValueError("entry line is over the 25-word gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
