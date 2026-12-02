import curses

import miniaudio #type: ignore

from pathlib import Path

import subprocess
import sys

from utils.generalFunctions import print, renameTerminal

import time

device = miniaudio.PlaybackDevice()

currentBeats: list[int] = []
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
        renameTerminal(songName)
        initiateSong(songSong, songEntryFile)
        songStartTime = time.time_ns() // 1_000_000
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
    currentBeats = list(set(beatList))

    lastBeat = 0
        
    pass

def test():
    print(currentBeats)