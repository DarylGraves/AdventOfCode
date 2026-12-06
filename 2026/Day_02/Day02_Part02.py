from pathlib import Path
import os

# ---------------------------------------------------------------------------- #
#                                   Variables                                  #
# ---------------------------------------------------------------------------- #

# ---------------------------------- Globals --------------------------------- #
global pattern, head, debug, completed_chars, count_of_chars
pattern = ['r', 'o', 'y', 'g', 'b', 'v']
head = 0 # Start on 'r'
debug = True
completed_chars = []
result = 0

# ---------------------------------------------------------------------------- #
#                                   Functions                                  #
# ---------------------------------------------------------------------------- #
def print_debug(text: str):
    """
    If debug is true we print to the screen.
    """

    global debug
    if(debug == True):
        print(text)

def find_largest_gap() -> tuple:
    global pattern, head
    chars = []

    scanner = head % len(pattern) # The current char in the pattern
    jump = 0 # How many hops we've made
    largest_gap = (jump, '')

    print_debug(f"Head starts at {pattern[scanner]}")

    while scanner <= len(pattern):
        print_debug(f"scanner = {scanner}")

        if scanner == len(pattern):
            print_debug(f"scanner is larger than pattern length so resetting scanner to zero")
            scanner = 0

        if pattern[scanner] not in count_of_chars:
            scanner += 1
            jump += 1
            continue

        if pattern[scanner] in chars:
            print_debug(f"We are back where we started so returning {largest_gap}")
            return largest_gap

        if jump == 0:
            print_debug(f"jump was zero so moving to next item")
            chars.append(pattern[scanner])
            scanner += 1
            jump += 1
            continue 

        largest_gap = (jump, pattern[scanner])
        scanner += 1
        jump += 1

# ---------------------------------------------------------------------------- #
#                                    Script                                    #
# ---------------------------------------------------------------------------- #
# Set working directory to the script folder
os.chdir(Path(__file__).resolve().parent)

# Load data
file = open("RealInput.txt")
steps = file.read().replace('\n', '')

# Create a dictionary with the count of each char
count_of_chars = {}
for char in steps:
    try:
        count_of_chars[char] += 1
    except:
        count_of_chars[char] = 1

# Starting with the first item
if pattern[0] in steps:
    result += len(pattern) * count_of_chars[pattern[0]]

completed_chars.append(pattern[0]) # Do it regardless

while len(completed_chars) != len(count_of_chars):
    next_jump = find_largest_gap() # [0] = no of jumps, [1] = letter
    completed_chars.append(next_jump[1])    

    result += next_jump[0]
    head += next_jump[0]
    if count_of_chars[next_jump[1]] > 1:
        try:
            result += len(pattern) * (count_of_chars[next_jump[1]] - 1)
        except:
            continue

print(result)