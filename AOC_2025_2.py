print("""
AOC 2025 Day 2, Parts 1 and 2
Title: Gift Shop
Subject: Sequences with repeating digits
""")

from time import time

with open("AOC_2025_2_input.txt") as f:
    lines = f.read().replace('\n','')

start_time = time()
s_ranges = [l.split('-') for l in lines.split(',')]
total = 0
for r in s_ranges:
    lower_bound = int(r[0])
    upper_bound = int(r[1])

    for i in range(lower_bound, upper_bound+1):
        string_val = str(i)
        length = len(string_val)
        if length%2:
            continue
        if string_val[0:length//2] == string_val[length//2:]:
            total += i

print("Found {0} IDs in {1:.3f} seconds.".format(total, time()-start_time))

start_time = time()
s_ranges = [l.split('-') for l in lines.split(',')]
total = 0
for r in s_ranges:
    lower_bound = int(r[0])
    upper_bound = int(r[1])

    for i in range(lower_bound, upper_bound+1):
        string_val = str(i)
        length = len(string_val)
        for group_size in [(i+1,length/(i+1) == length//(i+1)) for i in range(length//2)]:
            if group_size[1]:
                if string_val[0:group_size[0]]*(length//group_size[0]) == string_val:
                    total+=i
                    break;

print("Found {0} IDs in {1:.3f} seconds.".format(total, time()-start_time))
