import curses

import miniaudio #type: ignore

from pathlib import Path

import subprocess
import sys

from utils.generalFunctions import print, renameTerminal

import time

device = miniaudio.PlaybackDevice()

currentBeats: list[list[str]] = []
songStartTime = 0


def initiateSong(song, entryfile: Path):
    stream = miniaudio.stream_file(str(song))
    device.start(stream)
    subprocess.Popen(
        [sys.executable, str(entryfile)],
        cwd=str(Path.cwd().resolve())
    )


def main(stdscr: "curses.window", height, width, keybinds, currentSong):
    try:
        songFolder = currentSong[0]
        songName = currentSong[1]
        songEntryFile = currentSong[2]
        songSong = currentSong[3]
        # songBPM = currentSong[4]
        # songTimeSignature = currentSong[5]
        renameTerminal(songName)
        initiateSong(songSong, songEntryFile)
        while True:
            stdscr.erase()
            stdscr.refresh()
            pass
    except Exception as e:
        print(e)
    finally:
        device.close()

def loadBeats(beatList):
    global currentBeats
    currentBeats = beatList
    for action in currentBeats:
        match action[0]:
            case "BPM":
                pass
            case "TimeSignature":
                if action[2] % 2:
                    print("The denominator has to be a multiple of 2.")
                pass
            case "Beat":
                pass
    pass

def test():
    print(currentBeats)