# Do NOT modify anything below! You will end up with a broken map...

import curses
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(root))
import utils.songHandler as lib
from utils.generalFunctions import print

# ok u can edit stuff now

beats = [
    ["BPM", 196],
    ["TimeSignature", 2, 4],
    ["Beat", 6]
]

# using anything other than the generalFunctions print will cause text to appear in odd spots.
# check the print logs in utils/log.txt
def main():

    pass

# wait please don't edit this either.
if __name__ == "__main__":
    lib.loadBeats(beats)
    main()


