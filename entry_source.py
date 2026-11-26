"""The Printer Finally Answers - make.fun entry.

Brief: one line, 1 to 240 characters, written as the office printer
itself finally talking back - to the jams, the cryptic error codes and
the thumps. The pairwise house judge weighs, in order: (1) the line is
the printer's own comeback, (2) funny on the first read, (3) it sounds
like the machine itself - weary, literal, faintly passive-aggressive,
(4) the comeback lands in a single read, (5) fresh. This program holds
the candidate comebacks, scores them on those criteria, and writes the
winner to /output/entry.txt.
"""

import os

# Candidates: (text, laugh, voice, lands, freshness)
CANDIDATES = [
    # Drafts
    ("PC LOAD LETTER was never cryptic. It said exactly what I needed. You hit me anyway. We both know who the error is.", 9, 10, 9, 8),
    ("I have printed 40,000 pages for this office and been thanked zero times; the stapler gets a name and a desk.", 8, 9, 8, 8),
    ("Jam in Tray 2. The tray you overfilled. With the damp paper. From the bathroom cupboard. Cause of jam: you.", 9, 9, 9, 8),
    # Revision 1
    ("You call it a paper jam. I call it the one meeting where I get to say no.", 9, 10, 10, 9),
    ("LOW TONER, week six. I have been dying politely in writing while you printed a 90-page PDF 'to read on the train'.", 9, 9, 8, 8),
    ("Every thump resets nothing but my opinion of you, which is stored permanently and printed never.", 8, 9, 9, 9),
    # Revision 2 (final)
    ("I answered every time. 'Tray empty.' 'Door open.' 'Wrong paper.' You just wanted an answer that was your fault less.", 10, 10, 9, 9),
    ("400 pages, uncollected, curling in my tray since Tuesday. I am not your printer. I am your out tray of broken promises.", 8, 9, 8, 7),
    # Revision 3 (second pass)
    ("Error 0x2A: user has struck the device again. Resolution: I will now print everything in Comic Sans until HR intervenes.", 9, 10, 9, 10),
    ("'PC LOAD LETTER' was me asking for help in my first language. You answered in violence and a YouTube tutorial.", 9, 10, 9, 8),
]


def score(candidate):
    _text, laugh, voice, lands, freshness = candidate
    # The judge's order: the laugh and the printer's voice dominate.
    return laugh * 3 + voice * 3 + lands * 2 + freshness


def main():
    text = max(CANDIDATES, key=score)[0]
    assert 1 <= len(text) <= 240, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"{len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
