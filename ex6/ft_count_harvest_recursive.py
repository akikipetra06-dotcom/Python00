#!/usr/bin/env python3

def ft_count_harvest_recursive():
    harvest = int(input("Days until harvest: "))

    def count(day):
        if day > harvest:
            return
        print(f"Day {day}")
        count(day + 1)

    count(1)
    print("Harvest time!")
