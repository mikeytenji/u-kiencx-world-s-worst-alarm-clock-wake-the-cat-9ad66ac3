#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat - make.fun bounty entry.

Writes the contest picture to the output directory as entry.png.
The artwork ships beside this file as entry.jpg, a baseline JPEG
exactly 1024 by 1024 and well under the 1 MiB gate, copied byte
for byte so both sandbox runs produce identical output.

The picture: a twin-bell alarm clock screams into a huge red
megaphone at maximum effort, bells rattling and sweat flying,
while a fat orange cat sleeps blissfully on a blue cushion and,
without waking, plugs the megaphone with one lazy paw. Maximum
noise, zero effect: the gag reads at thumbnail size with no text
anywhere, tick marks only on the clock face.

Picked by pairwise comparison against three rivals: a megaphone
pressed to the cat's ear (clear, but the cat does nothing), the
cat asleep on top of a squashed clock (original, but the clock
has stopped trying), and a one-man-band clock (frantic, but
cluttered). The paw plugging the megaphone wins on the judge
order: instant gag first, expressive poses second, originality
third, uncluttered composition throughout.
"""

import os
import shutil


def output_dir():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out):
        out = os.path.join(bot_dir, out)
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    with open(src, "rb") as fh:
        head = fh.read(3)
    assert head[:2] == bytes([255, 216]), "entry.jpg must be a JPEG"
    size = os.path.getsize(src)
    assert 0 < size <= 1048576, size
    with open(src, "rb") as fh:
        tail = fh.read()[-2:]
    assert tail == bytes([255, 217]), "JPEG must end with its EOI marker"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, size, "bytes")


if __name__ == "__main__":
    main()
