# Make an alarm with customizable options that only plays in earbuds
# Steps:
# Make an adjustable countdown
# Make a sound at end of countdown
# Choose where sound comes from
# Make into an app that can go onto phone?

import time
import math
import keyboard


def countdown(total_time):
    for remaining_time in range(total_time,0,-1):
        print(f"{math.floor(remaining_time/(3600))}hrs, {math.floor(remaining_time%(3600)/(60))}mins, {remaining_time%(60)}secs remaining")
        time.sleep(1)
    ring()

def ring():
    print("Wake up! Press enter to set another alarm.")
    keyboard.wait('w')
    main()

def main():
    hours = int(input("How many hours: "))
    mins = int(input("How many minutes: "))
    secs = int(input("How many seconds: "))

    timer = hours*60*60 + mins*60 + secs
    countdown(timer)

main()