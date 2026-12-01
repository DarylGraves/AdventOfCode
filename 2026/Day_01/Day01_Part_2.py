# Load Data
file = open("RealInput.txt")
numbers = file.read().splitlines()

# Create dictionary with number and amount
dict = {}
for row in numbers:
    if row == "":
        continue

    try:
        dict[row] += 1
    except:
        dict[row] = 0

# Get 3x with top amounts
top = sorted(dict.items(), key=lambda x:x[1], reverse=False)
topNos = int(top[0][0]), int(top[1][0]), int(top[2][0])

# Result!
print(topNos[0] * topNos[1] * topNos[2])
