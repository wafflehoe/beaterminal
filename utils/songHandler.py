import curses

from utils.generalFunctions import print, renameTerminal

def main(stdscr: "curses.window", height, width, keybinds, currentSong):
    print(currentSong)
    songFolder = currentSong[0]
    songName = currentSong[1]
    songEntryFile = currentSong[2]
    songSong = currentSong[3]
    renameTerminal(songName)
    while True:
        stdscr.erase()
        stdscr.refresh()
        pass


