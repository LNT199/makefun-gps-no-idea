import os

ENTRY = "You have arrived at 42 Willowbend Drive. The house number failed to resolve, so every driveway on this street is now your front door."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(ENTRY)
print(ENTRY)
