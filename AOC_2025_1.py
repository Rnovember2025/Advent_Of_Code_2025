print("""
AOC 2025 Day 1, Part 1 and 2
Title: Secret Entrance
Subject: Times sequence passes zero
""")

with open("AOC_2025_1_input.txt") as f:
    lines = f.readlines()
    
vals = [int(l[0:-1].replace('R','').replace('L','-')) for l in lines]

pos,zeros = 50,0
for v in vals:        
    pos = (pos + v) % 100
    zeros += not pos
        
print(f"Dial points to zero {zeros} times.")
    
vals = [int(l[0:-1].replace('R','').replace('L','-')) for l in lines]

pos,zeros = 50,0
for v in vals:
    rotation_dir = int(abs(v)/v)
    rotation_mag = abs(v)
    while rotation_mag:
        pos+=rotation_dir
        if pos > 99:
            pos = 0
        elif pos < 0:
            pos = 99
        if pos == 0:
            zeros += 1
        rotation_mag-=1
    
print(f"Dial passes zero {zeros} times.")
