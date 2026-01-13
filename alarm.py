import time
import datetime
import pygame


def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}")

    sound = "Down The Rabbit- The Grey Room_Density & Time.mp3"
    is_running = True

    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Current time:", current_time)

        if current_time == alarm_time:
            print("Wake up Silly 🥳")

            pygame.mixer.init()
            pygame.mixer.music.load(sound)
            pygame.mixer.music.play()

            # Keep program running while music plays
            while pygame.mixer.music.get_busy():
                time.sleep(1)

            is_running = False

        time.sleep(1)


if __name__ == "__main__":
    alarm_time = input("Enter the alarm time (HH:MM:SS): ")
    set_alarm(alarm_time)