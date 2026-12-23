import curses
from pathlib import Path
import json
import miniaudio #type: ignore

# main menu stuff
from datetime import datetime
import random

#other modules for menus
import utils.songPicker
import utils.songHandler
from utils.generalFunctions import print, centerText, returnKeybinds, init, renameTerminal

location = "mainMenu"
device = miniaudio.PlaybackDevice()

# currently none of these are original songs and will not be pushed to the github so this won't work lmaooooo
menuMusic = [
    
]

#config (options)
optionsPath = Path(__file__).resolve().parent / "config" / "basicConfig.json"
optionsPath.resolve()


def getKeybinds():
    with open(optionsPath, "r") as file:
        jsonified = json.load(file)

    return jsonified["keybinds"]

def mainMenu(stdscr: "curses.window", height, width, keybinds):

    # minecraft like text for the menu uptop
    splashTextEndings = [
        "the worst rhythm game ever",
        "the only game to actively steal your soul",
        "why did i make this",
        "the first game to not get hyper-chroma at all",
        "sorry my bedtime's " + str(datetime.now().hour % 12) + "PM zZZ",
        f"XxxausYhwher {"red sus"} JiwjnnnXCiXxxausIn",
        "According to the laws of physics, a bee should not be ab"
    ]
    randomNumber = random.randint(0, len(splashTextEndings) - 1)
    splashText = f"beaterminal: {splashTextEndings[randomNumber]}"
    optionChosen = 1
    page = "mainMenu"
    options = {
        "mainMenu": [
            "Options",
            "Play",
            "Notes"
        ]
    }
    #key definitions, what should happen when I press up? left?
    def keyUp():
        if (page == "mainMenu"):
            print("up")

    def keyLeft():
        nonlocal optionChosen
        if (page == "mainMenu"):
            optionChosen = max(0, optionChosen - 1)

    def keyDown():
        if (page == "mainMenu"):
            print("up")
    
    def keyRight():
        nonlocal optionChosen
        if (page == "mainMenu"):
            optionChosen = min(2, optionChosen + 1)

    def keyEnter():
        nonlocal optionChosen
        global location
        if (page == "mainMenu"):
            if (optionChosen == 1):
                location = "songSelect"

    # keys = {
    #     curses.KEY_UP: keyUp,
    #     curses.KEY_LEFT: keyLeft,
    #     curses.KEY_RIGHT: keyRight,
    #     curses.KEY_DOWN: keyDown,
    #     curses.KEY_ENTER: keyEnter,
    #     10: keyEnter,
    #     13: keyEnter,
    # }

    keys = returnKeybinds(
        keybinds,
        keyUp,
        keyDown,
        keyLeft,
        keyRight,
        keyEnter
        )

    print(keys)
    backgroundElements: list[list[int]] = []
    timeSinceLastDrop = 0

    # render the main menu

    def renderMainMenu():
        # background
        nonlocal backgroundElements
        nonlocal timeSinceLastDrop    

        stdscr.erase()
        for i in range(len(backgroundElements)):
            if (timeSinceLastDrop == 0):
                if (random.randint(0,12) == 0):
                    if (backgroundElements[i][0] - 1 <= 0):
                        backgroundElements[i][0] += 1
                    elif (backgroundElements[i][0] + 1 >= width):
                        backgroundElements[i][0] -= 1
                    else:
                        if (random.randint(0,1) == 0):
                            backgroundElements[i][0] += 1
                        else:
                            backgroundElements[i][0] -= 1
                backgroundElements[i][1] += 1
            if (backgroundElements[i][1] < height - 1):
                stdscr.addch(backgroundElements[i][1], backgroundElements[i][0], "O")


        if (timeSinceLastDrop == 0):
            timeSinceLastDrop = random.randint(5000, 7000)
            for i in range(width):
                if (random.randint(0, 300) == 0):
                    backgroundElements.append([i, 1])
        else:
            timeSinceLastDrop -= 1
        
        #actual options
        stdscr.addstr(0, centerText(splashText, width, 1/2), splashText, curses.A_BOLD)
        stdscr.addstr(int(height/2), centerText(options[page][0], width, 1/4), options[page][0])
        stdscr.addstr(int(height/2), centerText(options[page][1], width, 2/4), options[page][1], curses.color_pair(1))
        stdscr.addstr(int(height/2), centerText(options[page][2], width, 3/4), options[page][2])    
        # cursor
        stdscr.addch(int(height/2), centerText(options[page][optionChosen], width, (optionChosen + 1)/4) - 1, ">")
    
    # main game loop
    while True:        
        global location
        key = stdscr.getch()        
        if (location != "mainMenu"):
            break
                
        if (page == "mainMenu"):
            renderMainMenu()        
            handler = keys.get(key)
            if handler:
                handler()


    pass

chosenSong = ([])


def main(stdscr: 'curses.window'):
    stream = miniaudio.stream_file(str())
    device.start(stream)

    keybinds = getKeybinds()
    stdscr.clear()

    curses.initscr()
    curses.curs_set(0)

    curses.start_color()
    curses.use_default_colors()
    curses.init_pair(1, curses.COLOR_GREEN, -1)

    stdscr.nodelay(True)
    stdscr.keypad(True)
    while True:

        


        global location
        global chosenSong
        height, width = stdscr.getmaxyx()
        match location:
            case "mainMenu":
                mainMenu(stdscr, height, width, keybinds)
            case "songSelect":
                location, chosenSong = utils.songPicker.main(stdscr, height, width, keybinds)
            case "songLoader":
                utils.songHandler.main(stdscr, height, width, keybinds, chosenSong)
            

if __name__ == "__main__":
    renameTerminal("hai")
    init()
    curses.wrapper(main)