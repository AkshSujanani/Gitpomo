import time

def convert(elapse):
    """ Return the converted time from minutes to seconds """
    temp = elapse * 60
    return temp

def timer(elapse):
    """ Holds the timer logic """
    if (elapse<convert(30)):
        time.sleep(elapse)
        print("Work Session Over :)")
    else:
        while elapse>0:
            if(elapse>convert(25)):
                time.sleep(elapse-convert(25))
                print("Break Time!!")
                time.sleep(convert(1))
                print("Back To Work!!")
                elapse = elapse-convert(25)
            else:
                time.sleep(elapse)

        print("Work Session Over :)")



while True:
    try:
        elapse = int(input("Enter the time to wait in Minutes: "))
        break
    except ValueError:
        continue

elapse = convert(elapse)
timer(elapse)

# if (elapse<30):
#     timer(elapse)
#     print("Work Session Over :)")
