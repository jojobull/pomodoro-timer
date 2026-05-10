"""Pomodoro Timer -- a simple 25-minute work timer using tkinter."""

import tkinter as tk
import winsound

WORK_MINUTES = 25
TOTAL_SECONDS = WORK_MINUTES * 60


class PomodoroApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pomodoro Timer")
        self.geometry("350x400")
        self.resizable(False, False)
        self.configure(bg="#f0f0f0")

        self.remaining = TOTAL_SECONDS
        self.state = "IDLE"  # IDLE | RUNNING | PAUSED
        self.after_id = None
        self.session_count = 0

        self._create_widgets()
        self._update_display()
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    def _create_widgets(self):
        main_frame = tk.Frame(self, bg="#f0f0f0")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        self.time_label = tk.Label(
            main_frame,
            text="25:00",
            font=("TkDefaultFont", 48, "bold"),
            fg="#000000",
            bg="#f0f0f0",
        )
        self.time_label.pack(pady=(40, 10))

        self.status_label = tk.Label(
            main_frame,
            text="Ready",
            font=("TkDefaultFont", 12),
            fg="#666666",
            bg="#f0f0f0",
        )
        self.status_label.pack(pady=(0, 5))

        self.session_label = tk.Label(
            main_frame,
            text="Sessions: 0",
            font=("TkDefaultFont", 10),
            fg="#888888",
            bg="#f0f0f0",
        )
        self.session_label.pack(pady=(0, 30))

        btn_frame = tk.Frame(main_frame, bg="#f0f0f0")
        btn_frame.pack()

        self.start_btn = tk.Button(
            btn_frame,
            text="Start",
            width=10,
            bg="#4CAF50",
            fg="white",
            font=("TkDefaultFont", 10, "bold"),
            command=self.start_timer,
        )
        self.start_btn.pack(side="left", padx=5)

        self.pause_btn = tk.Button(
            btn_frame,
            text="Pause",
            width=10,
            bg="#FF9800",
            fg="white",
            font=("TkDefaultFont", 10, "bold"),
            command=self.pause_timer,
        )
        self.pause_btn.pack(side="left", padx=5)

        self.reset_btn = tk.Button(
            btn_frame,
            text="Reset",
            width=10,
            bg="#f44336",
            fg="white",
            font=("TkDefaultFont", 10, "bold"),
            command=self.reset_timer,
        )
        self.reset_btn.pack(side="left", padx=5)

    def _update_display(self):
        mins = self.remaining // 60
        secs = self.remaining % 60
        self.time_label.config(text=f"{mins:02d}:{secs:02d}")

        if self.state == "RUNNING":
            self.time_label.config(fg="#006400")
            self.status_label.config(text="Running...")
        elif self.state == "PAUSED":
            self.time_label.config(fg="#CC6600")
            self.status_label.config(text="Paused")
        else:
            self.time_label.config(fg="#000000")
            self.status_label.config(text="Ready")

        self.session_label.config(text=f"Sessions: {self.session_count}")

    def start_timer(self):
        if self.state == "RUNNING":
            return
        self.state = "RUNNING"
        self._update_display()
        self._tick()

    def pause_timer(self):
        if self.state != "RUNNING":
            return
        if self.after_id is not None:
            self.after_cancel(self.after_id)
            self.after_id = None
        self.state = "PAUSED"
        self._update_display()

    def reset_timer(self):
        if self.after_id is not None:
            self.after_cancel(self.after_id)
            self.after_id = None
        self.remaining = TOTAL_SECONDS
        self.state = "IDLE"
        self._update_display()

    def _tick(self):
        if self.state != "RUNNING":
            return
        if self.remaining <= 0:
            self._play_sound()
            self.session_count += 1
            self.remaining = TOTAL_SECONDS
            self.state = "IDLE"
            self._update_display()
            return
        self.remaining -= 1
        self._update_display()
        self.after_id = self.after(1000, self._tick)

    def _play_sound(self):
        try:
            for _ in range(3):
                winsound.Beep(1000, 200)
        except RuntimeError:
            pass

    def _on_close(self):
        if self.after_id is not None:
            self.after_cancel(self.after_id)
            self.after_id = None
        self.destroy()


if __name__ == "__main__":
    app = PomodoroApp()
    app.mainloop()
