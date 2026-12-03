# ***
# Program: Battleship
# Author: Thomas Manuel
# Date: 11/29/26
# Description: Battleship four ships are hidden at random on a 5 x 5 board,
#              and the player has 10 turns to find them by entering a row and column to fire at. 
#              Each shot is reported as a hit or a miss with a sound effect, misses get a
#              hot or cold hint, and the full board is revealed at the end.
#Bonuses:
#       Hot - Cold 
#       Sound for hit - miss
# Used google search for Os.system first line
# ***



import random                                                           # used to place the dots at random spots
import pygame                                                           # used to play the sound effects
import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"                          # hides the pygame hello prompt 

BOARD_SIZE = 5                                                          # the board is 5 x 5
NUM_DOTS = 4                                                            # how many dots get hidden
MAX_TURNS = 10                                                          # how many shots the player gets
COLUMN_LETTERS = "ABCDE"                                                # the letter for each column

EMPTY = "~"                                                             # a spot that hasn't been shot
DOT = "🚢"                                                              # a hidden dot
HIT = "💥"                                                              # a dot that got hit
MISS = "💧"                                                             # a shot that missed

HIT_SOUND = "gun_44mag_11.wav"                                          # plays on a hit
MISS_SOUND = "splash2 (1).wav"                                          # plays on a miss
KABOOM_SOUND = "explosion_x.wav"

pygame.init()                                                           # starts pygame
pygame.mixer.init()                                                     # starts pygame's sound player


def playSound(fileName):
    """
    Description: Plays a sound file and waits one second so it can finish.

    Parameters:
    - fileName: the name of the .wav file to play

    Returns:
    - None
    """
    sfx = pygame.mixer.Sound(fileName)                                  # loads the sound file
    sfx.set_volume(0.7)                                                 # sets the volume to 70%
    sfx.play()
    pygame.time.delay(1000)                                             # pauses 1 second so the sound isn't cut off


def initBoard(board):
    """
    Description: Fills every cell on the board with an empty spot.

    Parameters:
    - board: the empty list that will become the 2D board

    Returns:
    - None
    """
    for r in range(BOARD_SIZE):                                         # one pass for each row
        row = []
        for c in range(BOARD_SIZE):                                     # one pass for each column
            row.append(EMPTY)                                           # every spot starts empty
        board.append(row)                                               # adds the finished row to the board


def placeDots(board, numDots):
    """
    Description: Places dots at random cells, re-rolling if a cell
    already has a dot.

    Parameters:
    - board: the 2D list for the game board
    - numDots: how many dots to place

    Returns:
    - None
    """
    placed = 0
    while placed < numDots:                                             # keeps going until every dot is placed
        row = random.randint(0, BOARD_SIZE - 1)                         # random row
        col = random.randint(0, BOARD_SIZE - 1)                         # random column
        if board[row][col] != DOT:                                      # only places it if the spot is free
            board[row][col] = DOT
            placed = placed + 1


def isValidCell(row, col, size):
    """
    Description: Checks if a row and column are on the board.

    Parameters:
    - row: the row number (starting at 0)
    - col: the column number (starting at 0)
    - size: how many rows and columns the board has

    Returns:
    - bool: True if the cell is on the board, False if not
    """
    return row >= 0 and row < size and col >= 0 and col < size          # both must be inside the board


def printBoard(board, revealDots):
    """
    Description: Shows the board with hits, misses and unknown cells.
    Hidden dots are only shown when revealDots is True.

    Parameters:
    - board: the 2D list for the game board
    - revealDots: True to show where the dots are, False to hide them

    Returns:
    - None
    """
    header = "   "
    for col in range(BOARD_SIZE):
        header = header + COLUMN_LETTERS[col] + " "                     # builds the A B C D E line
    print(header)

    for r in range(BOARD_SIZE):
        line = str(r + 1).rjust(2) + " "                                # row number on the left
        for c in range(BOARD_SIZE):
            if board[r][c] == DOT and not revealDots:                   # hides dots during the game
                line = line + EMPTY + " "
            else:
                line = line + board[r][c] + " "
        print(line)


def printStatus(turnsLeft, dotsLeft):
    """
    Description: Shows how many turns the player has left and how many
    dots are still hidden.

    Parameters:
    - turnsLeft: the number of shots the player has left
    - dotsLeft: the number of dots not hit yet

    Returns:
    - None
    """
    print("Turns left: " + str(turnsLeft))
    print("Ships left: " + str(dotsLeft))


def getShot(board):
    """
    Description: Asks the player for a row and column and keeps asking
    until they enter a valid cell they haven't already shot.

    Parameters:
    - board: the 2D list for the game board

    Returns:
    - tuple: the row and column of the shot (starting at 0)
    """
    while True:                                                         # keeps asking until the shot is good
        try:
            row = int(input("Enter a row (1-5): ")) - 1                 # -1 so row 1 becomes 0
        except ValueError:                                              # runs if they type something that isn't a number
            print("Error: the row must be a number from 1-5.")
            continue

        letter = input("Enter a column (A-E): ").upper()                # .upper() so a and A both work
        if len(letter) != 1 or letter not in COLUMN_LETTERS:            # must be one letter from A-E
            print("Error: the column must be a letter from A-E.")
            continue
        col = COLUMN_LETTERS.index(letter)                              # turns the letter into a number, A = 0

        if not isValidCell(row, col, BOARD_SIZE):                       # makes sure the spot is on the board
            print("Error: that spot is not on the board.")
            continue

        if board[row][col] == HIT or board[row][col] == MISS:           # blocks repeat shots
            print("You already shot there, try again.")
            continue

        return row, col


def fireShot(board, row, col):
    """
    Description: Updates the board for the shot and returns the result.

    Parameters:
    - board: the 2D list for the game board
    - row: the row of the shot
    - col: the column of the shot

    Returns:
    - str: "hit" if a dot was there, "miss" if not
    """
    if board[row][col] == DOT:                                          # there was a dot at this spot
        board[row][col] = HIT
        return "hit"
    else:
        board[row][col] = MISS
        return "miss"


def reportResult(result):
    """
    Description: Tells the player if their shot hit or missed and plays
    the matching sound.

    Parameters:
    - result: "hit" or "miss"

    Returns:
    - None
    """
    if result == "hit":
        print("It's a Hit!")
        playSound(HIT_SOUND)
    else:
        print("It's a Miss.")
        playSound(MISS_SOUND)


def hotOrCold(board, row, col):
    """
    Description: Tells the player how close their shot was to the
    nearest dot that hasn't been hit.

    Parameters:
    - board: the 2D list for the game board
    - row: the row of the shot
    - col: the column of the shot

    Returns:
    - None
    """
    closest = BOARD_SIZE * 2                                            # starts bigger than any real distance
    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            if board[r][c] == DOT:                                      # only checks dots that are still hidden
                distance = abs(r - row) + abs(c - col)                  # steps up/down plus steps left/right
                if distance < closest:                                  # keeps the smallest distance
                    closest = distance

    if closest == 1:                                                    # right next to a dot
        print("You're hot!")
    elif closest == 2:                                                  # two steps away
        print("You're warm.")
    else:                                                               # three or more steps away
        print("You're cold.")


def countDotsLeft(board):
    """
    Description: Counts how many dots have not been hit yet.

    Parameters:
    - board: the 2D list for the game board

    Returns:
    - int: the number of dots left
    """
    count = 0
    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            if board[r][c] == DOT:                                      # each hidden dot adds 1
                count = count + 1
    return count


def isGameOver(turnsLeft, dotsLeft):
    """
    Description: Checks if the game is over.

    Parameters:
    - turnsLeft: the number of shots the player has left
    - dotsLeft: the number of dots not hit yet

    Returns:
    - bool: True if all dots are hit or there are no turns left
    """
    return turnsLeft == 0 or dotsLeft == 0                              # over if either one hits zero


def main():
    """
    Description: Sets up the game and runs the turns until the game is over.

    Parameters:
    - None

    Returns:
    - None
    """
    board = []                                                          # the 2D board, filled in by initBoard
    turnsLeft = MAX_TURNS                                               # the player starts with 10 turns

    initBoard(board)
    placeDots(board, NUM_DOTS)
    dotsLeft = countDotsLeft(board)

    print("Welcome to Battleship!")

    while not isGameOver(turnsLeft, dotsLeft):                          # one pass of this loop is one turn
        printBoard(board, False)                                        # False keeps the dots hidden
        printStatus(turnsLeft, dotsLeft)
        row, col = getShot(board)
        result = fireShot(board, row, col)
        reportResult(result)
        if result == "miss":                                            # only give a hint when they miss
            hotOrCold(board, row, col)
        turnsLeft = turnsLeft - 1                                       # uses up one turn
        dotsLeft = countDotsLeft(board)                                 # updates the count after the shot

    printBoard(board, True)                                             # True shows where every dot was
    if dotsLeft == 0:                                                   # every dot was found
        print("KABOOM! You found all the dots. You win!")
        playSound(KABOOM_SOUND)
    else:                                                               # ran out of turns first
        print("Out of turns! You found " + str(NUM_DOTS - dotsLeft) + " of " + str(NUM_DOTS) + " dots.")


if __name__ == "__main__":                                              # only runs when this file is run directly
    main()                                                              # starts the game
