import time
import os
import subprocess
from notify import Notify

notify = Notify()

class TimerWatch:

    def clrscr(self) -> None:
        """ Function to clear console screen """
        subprocess.run('cls' if os.name == 'nt' else 'clear')

    def convert(self, elapse) -> int:
        """ Return the converted time from minutes to seconds """
        temp = elapse * 60
        return temp

    def time_display(self, tm) -> None:
        """ Function to display time in hour:min:sec format """
        minutes, seconds = divmod(tm, 60)
        hours, minutes= divmod(minutes, 60)
        print(f"{hours:02d}:{minutes:02d}:{seconds:02d}")


    def timer(self, elapse) -> None:
        """ Holds the timer logic """
        notify.start()
        while (elapse!= 0):
            self.time_display(elapse)

            if (elapse <= self.convert(30)):
                time.sleep(1)
                elapse = elapse-1
                self.clrscr()
            else:
                work_phase = self.convert(25)
                while(work_phase != 0):
                    self.time_display(elapse)

                    minutes, seconds = divmod(work_phase, 60);
                    print(f"{minutes:02d}:{seconds:02d}")

                    time.sleep(1)
                    work_phase = work_phase-1
                    elapse = elapse-1
                    self.clrscr()

                break_phase = self.convert(5)
                while(break_phase != 0):
                    self.time_display(elapse)

                    minutes, seconds = divmod(break_phase, 60);
                    print(f"{minutes:02d}:{seconds:02d}")

                    time.sleep(1)
                    break_phase = break_phase-1
                    self.clrscr()

        notify.session_over()
        print("Work Session Over :)")



# while True:
#     try:
#         elapse = int(input("Enter the time to wait in Minutes: "))
#         break
#     except ValueError:
#         continue

# elapse = convert(elapse)
# timer(elapse)
