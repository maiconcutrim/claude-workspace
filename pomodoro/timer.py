import time
import sys

from .config import COLORS
from .ui import c, beep, progress_bar, format_time
from .input import WINDOWS, kbhit_nonblock, read_key


def run_timer(label, total_seconds, color):
    """Run a countdown timer. Returns 'done', 'skip', or 'quit'."""
    start = time.time()
    paused = False
    pause_start = 0
    pause_total = 0

    if not WINDOWS:
        import termios
        import tty
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        tty.setcbreak(fd)

    try:
        while True:
            now = time.time()
            if not paused:
                elapsed = now - start - pause_total
            else:
                elapsed = pause_start - start - pause_total

            remaining = total_seconds - elapsed

            if remaining <= 0:
                remaining = 0

            bar, pct = progress_bar(elapsed, total_seconds)

            print(COLORS["clear"], end="")
            print()
            print(c("bold", c(color, f"  🍅 POMODORO TERMINAL")))
            print()
            print(c(color, f"  {label}"))
            print()
            print(f"  {c(color, bar)}  {c('white', f'{pct}%')}")
            print()
            if paused:
                print(c("yellow", f"  ⏸  PAUSADO — {format_time(remaining)} restando"))
            else:
                print(c("white", f"  ⏱  {format_time(remaining)} restando"))
            print()
            print(c("gray", "  [p] pausar/continuar   [s] pular   [q] sair"))

            if remaining <= 0:
                beep(2)
                time.sleep(0.5)
                return "done"

            if kbhit_nonblock():
                key = read_key().lower()
                if key == "q":
                    return "quit"
                elif key == "s":
                    return "skip"
                elif key == "p":
                    if paused:
                        pause_total += time.time() - pause_start
                        paused = False
                    else:
                        pause_start = time.time()
                        paused = True

            time.sleep(0.5)
    finally:
        if not WINDOWS:
            import termios
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
