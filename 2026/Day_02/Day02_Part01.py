global pattern, pointer
pattern, pointer = ['r', 'o', 'y', 'g', 'b', 'v'], 0

def get_interval(finding: str) -> int:
    """
    Finds the gap between two chars in the pattern
    """
    global pointer # Bring in this var for use

    # If both are the same, must be widest jump
    if pattern[pointer] == finding:
        return len(pattern)

    # Scan for next char
    jumps = 0
    while pattern[pointer] != finding:
        jumps += 1
        pointer += 1
        # If we've scanned to the end of the pattern, reset
        if pointer >= len(pattern):
            pointer = 0

    return jumps

file = open("RealInput.txt")
steps = file.read()

result = 0
for i in range(len(steps) -1):
    result += get_interval(steps[i])

print(result)
