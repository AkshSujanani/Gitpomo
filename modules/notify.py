from plyer import notification

class Notify:
    def start(self):
        assert notification.notify is not None      # Tells pyright that notify cannot be none
        notification.notify(
                title = "Work Session has started 🎯",
                app_name = "Pomodro TUI",
                timeout = 5
        )
    def session_over(self):
        assert notification.notify is not None      # Tells pyright that notify cannot be none
        notification.notify(
            title = "Work Session Over 😊",
            app_name = "Pomodro TUI",
            timeout = 5
        )

    def break_time(self):
        assert notification.notify is not None      # Tells pyright that notify cannot be none
        notification.notify(
            title = "Break Time has Started!!",
            message = "5 min break time has started cancel from the TUI",
            app_name = "Pomodro TUI",
            timeout = 10
        )

    def break_over(self):
        assert notification.notify is not None      # Tells pyright that notify cannot be none
        notification.notify(
            title = "break Time has Ended!!",
            message = "Focus time has started extend break from TUI",
            app_name = "Pomodro TUI",
            timeout = 10
        )
