import time
from notify import Notify

notify = Notify()

def convert(elapse):
    """ Return the converted time from minutes to seconds """
    temp = elapse * 60
    return temp

def timer(elapse):
    """ Holds the timer logic """
    notify.start()
    if (elapse<convert(30)):
        time.sleep(elapse)
        notify.session_over()
        print("Work Session Over :)")
    else:
        while elapse>0:
            if(elapse>convert(25)):
                time.sleep(elapse-convert(25))
                notify.break_time()
                print("Break Time!!")
                time.sleep(convert(1))
                notify.break_over()
                print("Back To Work!!")
                elapse = elapse-convert(25)
            else:
                time.sleep(elapse)
        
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
