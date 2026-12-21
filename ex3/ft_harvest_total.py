#!/usr/bin/env python3

def ft_harvest_total():
    total = 0
    i = 1
    while i <= 3:
        total += int(input(f"Day {i} harvest: "))
        i += 1
    print(f"Total harvest: {total}")
