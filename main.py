# Python Alarm Clock
import time
import datetime
import pygame
import sys

def get_valid_alarm_time():
    while True:

        try:
            alarm_time = input("Enter the alarm time (HH:MM:SS): ")
        except KeyboardInterrupt:
            print()
            print("You have stopped the alarm.")
            # a way to stop your entire Python program immediately and exit cleanly
            sys.exit()

        try:
            # string parse time
            datetime.datetime.strptime(alarm_time, "%H:%M:%S")
            return alarm_time
        except ValueError:
            print("Invalid time format! Please enter time as HH:MM:SS.")

try:
    def set_alarm(alarm_time):
        sound_file = "my_music.mp3"
        is_running = True

        while is_running:
            current_time = datetime.datetime.now().strftime("%H:%M:%S")

            if current_time > alarm_time:
                print("Your time is in the past. Enter a future time.")
                alarm_time = get_valid_alarm_time()
                # goes back to the top of the loop
                continue

            print(f"Alarm set for {alarm_time}")
            is_running = False

            last_printed_time = "" # Track last printed time to avoid repeats

            while True:
                current_time = datetime.datetime.now().strftime("%H:%M:%S")

                if current_time != last_printed_time:
                    print(current_time)
                    last_printed_time = current_time

                if current_time == alarm_time:
                    print("WAKE UP! 😫")

                    # init stands for initialize
                    pygame.mixer.init()
                    pygame.mixer.music.load(sound_file)
                    pygame.mixer.music.play()

                    while pygame.mixer.music.get_busy():
                        time.sleep(1)

                    break
                # checks 10 times per second rather than millions to reduce CPU usage
                time.sleep(0.1)

        print("You slept through the entire alarm! 😴")

    if __name__ == '__main__':
        alarm_time = get_valid_alarm_time()
        set_alarm(alarm_time)

except KeyboardInterrupt:
    print("You have stopped the alarm.")

