from notify import Notify

notify = Notify()

class TimerWatch:

    def __init__(self, target):
        self.elapse = target

    def convert(self, elapse) -> int:
        """ Return the converted time from minutes to seconds """
        temp = elapse * 60
        return temp

    def time_remaining(self) -> None:
        print() 
