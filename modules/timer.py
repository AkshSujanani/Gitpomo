from modules.notify import Notify

notify = Notify()

class TimerWatch:

    def __init__(self, target):
        self.elapse = self.convert(target)

    def convert(self, elapse) -> int:
        """ Return the converted time from minutes to seconds """
        temp = elapse * 60
        return temp

    def work_state(self):
        min, sec = divmod(self.elapse, 60)
        hour, min = divmod(min, 60)
        print(f"{hour}:{min}:{sec}")
        self.elapse= self.elapse-1
