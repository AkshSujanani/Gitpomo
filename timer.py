import time
import os
import subprocess
from notify import Notify

notify = Notify()

def clrscr() -> None:
    """ Function to clear console screen """
    subprocess.run('cls' if os.name == 'nt' else 'clear')

def convert(elapse) -> int:
    """ Return the converted time from minutes to seconds """
    temp = elapse * 60
    return temp

def time_display(tm) -> None:
    """ Function to display time in hour:min:sec format """
    minutes, seconds = divmod(tm, 60)
    hours, minutes= divmod(minutes, 60)
    print(f"{hours:02d}:{minutes:02d}:{seconds:02d}")


def timer(elapse) -> None:
    """ Holds the timer logic """
    notify.start()
    while (elapse!= 0):
        time_display(elapse)

        if (elapse <= convert(30)):
            time.sleep(1)
            elapse = elapse-1
            clrscr()
        else:
            work_phase = convert(25)
            while(work_phase != 0):
                time_display(elapse)

                minutes, seconds = divmod(work_phase, 60);
                print(f"{minutes:02d}:{seconds:02d}")

                time.sleep(1)
                work_phase = work_phase-1
                elapse = elapse-1
                clrscr()
            
            break_phase = convert(5)
            while(break_phase != 0):
                time_display(elapse)

                minutes, seconds = divmod(break_phase, 60);
                print(f"{minutes:02d}:{seconds:02d}")

                time.sleep(1)
                break_phase = break_phase-1
                clrscr()

    notify.session_over()
    print("Work Session Over :)")



while True:
    try:
        elapse = int(input("Enter the time to wait in Minutes: "))
        break
    except ValueError:
        continue

elapse = convert(elapse)
timer(elapse)
