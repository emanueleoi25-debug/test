

with open('input.txt', 'r') as file:
    lines = file.readlines()

num_righe = len(lines)

num_parole = 0
for line in lines:
    parole = line.split()
    num_parole += len(parole)


print(f"il numero di parole è: {num_parole} parole")
print(f"Il numero di righe è: {num_righe} righe")

