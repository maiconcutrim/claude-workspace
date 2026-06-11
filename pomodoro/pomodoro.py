import time
import sys
import os
import json
import datetime
import threading

try:
    import msvcrt
    WINDOWS = True
except ImportError:
    import tty
    import termios
    WINDOWS = False

WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 15
SESSIONS_BEFORE_LONG = 4

HISTORY_FILE = os.path.join(os.path.dirname(__file__), "history.json")

COLORS = {
    "red":    "\033[91m",
    "green":  "\033[92m",
    "yellow": "\033[93m",
    "blue":   "\033[94m",
    "cyan":   "\033[96m",
    "white":  "\033[97m",
    "gray":   "\033[90m",
    "reset":  "\033[0m",
    "bold":   "\033[1m",
    "clear":  "\033[2J\033[H",
}

def c(color, text):
    return f"{COLORS[color]}{text}{COLORS['reset']}"

def beep(times=1):
    for _ in range(times):
        print("\a", end="", flush=True)
        time.sleep(0.15)

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE) as f:
            return json.load(f)
    return {"sessions": [], "total_work_minutes": 0}

def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)

def add_session(history, session_type, minutes):
    history["sessions"].append({
        "type": session_type,
        "minutes": minutes,
        "date": datetime.datetime.now().isoformat()
    })
    if session_type == "work":
        history["total_work_minutes"] += minutes
    save_history(history)

def today_sessions(history):
    today = datetime.date.today().isoformat()
    return [s for s in history["sessions"] if s["date"].startswith(today)]

def progress_bar(elapsed, total, width=40):
    ratio = elapsed / total
    filled = int(ratio * width)
    bar = "█" * filled + "░" * (width - filled)
    pct = int(ratio * 100)
    return bar, pct

def format_time(seconds):
    m, s = divmod(int(seconds), 60)
    return f"{m:02d}:{s:02d}"

def kbhit_nonblock():
    """Returns True if a key was pressed (cross-platform, non-blocking)."""
    if WINDOWS:
        return msvcrt.kbhit()
    else:
        import select
        return select.select([sys.stdin], [], [], 0)[0] != []

def read_key():
    if WINDOWS:
        return msvcrt.getch().decode("utf-8", errors="ignore")
    else:
        return sys.stdin.read(1)

def run_timer(label, total_seconds, color):
    """Run a countdown timer. Returns 'done', 'skip', or 'quit'."""
    start = time.time()
    paused = False
    pause_start = 0
    pause_total = 0

    if not WINDOWS:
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

            # Check key press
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
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

def show_stats(history):
    print(COLORS["clear"], end="")
    print()
    print(c("bold", c("cyan", "  📊 ESTATÍSTICAS")))
    print()

    today = today_sessions(history)
    work_today = [s for s in today if s["type"] == "work"]
    total_today = sum(s["minutes"] for s in work_today)

    print(c("white", f"  Hoje:"))
    print(f"    Sessões de foco: {c('green', str(len(work_today)))}")
    print(f"    Tempo focado:    {c('green', f'{total_today} min')}  ({c('gray', f'{total_today//60}h {total_today%60}min')})")
    print()

    total_all = history["total_work_minutes"]
    total_sessions = len([s for s in history["sessions"] if s["type"] == "work"])
    print(c("white", f"  Total histórico:"))
    print(f"    Sessões:         {c('cyan', str(total_sessions))}")
    print(f"    Tempo focado:    {c('cyan', f'{total_all} min')}  ({c('gray', f'{total_all//60}h {total_all%60}min')})")
    print()
    input(c("gray", "  Pressione Enter para continuar..."))

def main():
    os.system("cls" if WINDOWS else "clear")
    history = load_history()
    session_count = 0  # work sessions completed this run

    print(COLORS["clear"], end="")
    print()
    print(c("bold", c("red", "  🍅 POMODORO TERMINAL")))
    print()
    print(c("white", "  Bem-vindo! Vamos focar."))
    print()
    print(c("gray", f"  Foco: {WORK_MIN}min  |  Pausa curta: {SHORT_BREAK_MIN}min  |  Pausa longa: {LONG_BREAK_MIN}min"))
    print()
    print(c("gray", "  [Enter] começar   [e] ver estatísticas   [q] sair"))
    print()

    key = input("  > ").strip().lower()
    if key == "q":
        return
    if key == "e":
        show_stats(history)

    while True:
        # --- Work session ---
        elapsed_sessions = session_count % SESSIONS_BEFORE_LONG
        print(COLORS["clear"], end="")
        print()
        print(c("bold", c("red", f"  🍅 Sessão de foco #{session_count + 1}")))
        print()
        print(c("gray", f"  ({elapsed_sessions + 1}/{SESSIONS_BEFORE_LONG} antes da pausa longa)"))
        print()

        result = run_timer(
            f"Sessão de foco #{session_count + 1} — CONCENTRE-SE!",
            WORK_MIN * 60,
            "red"
        )

        if result == "quit":
            break

        if result == "done":
            add_session(history, "work", WORK_MIN)

        session_count += 1

        # --- Break ---
        if session_count % SESSIONS_BEFORE_LONG == 0:
            break_label = "☕ PAUSA LONGA — você merece!"
            break_seconds = LONG_BREAK_MIN * 60
            break_color = "blue"
        else:
            break_label = "🌿 PAUSA CURTA — respire fundo"
            break_seconds = SHORT_BREAK_MIN * 60
            break_color = "green"

        result = run_timer(break_label, break_seconds, break_color)

        if result == "quit":
            break

    # Final stats
    print(COLORS["clear"], end="")
    print()
    print(c("bold", c("cyan", "  Até logo! Veja o que você fez hoje:")))
    print()
    today = today_sessions(history)
    work_today = [s for s in today if s["type"] == "work"]
    total_today = sum(s["minutes"] for s in work_today)
    print(f"  Sessões concluídas hoje: {c('green', str(len(work_today)))}")
    print(f"  Tempo focado hoje:       {c('green', f'{total_today} min')}")
    print()

if __name__ == "__main__":
    main()
