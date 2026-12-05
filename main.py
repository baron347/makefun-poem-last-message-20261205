"""A Poem for the Last Message You Never Sent — make.fun entry.

Writes one original poem in English to /output/entry.txt: the 2 a.m.
text that was typed, backspaced, and never sent. Deterministic,
stdlib only, no network, no randomness, no model call.
"""

import os

POEM = """Unsent

At 2 a.m. I typed it all out —
I miss you, I was wrong, come home —
and watched the cursor blink its patient doubt
until my thumb found backspace, and the phone
went dark again, the way a room does
when someone leaves and doesn't say goodbye.

The apology still lives in drafts,
a small white ghost that never learned to fly.
It knows the shape of everything I meant:
the winter light, your laugh, the kitchen chair
still pulled out where you sat. I never sent
the only honest sentence I had there.

So here it is, at last, in ink:
I miss you. I was wrong. Forgive the silence.
The message died unsent — but not the thing
it carried. Some words outlive their sending.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
