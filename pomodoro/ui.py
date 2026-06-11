import time

from .config import COLORS
from .history import today_sessions


def c(color, text):
    return f"{COLORS[color]}{text}{COLORS['reset']}"


def beep(times=1):
    for _ in range(times):
        print("\a", end="", flush=True)
        time.sleep(0.15)


def progress_bar(elapsed, total, width=40):
    ratio = elapsed / total
    filled = int(ratio * width)
    bar = "█" * filled + "░" * (width - filled)
    pct = int(ratio * 100)
    return bar, pct


def format_time(seconds):
    m, s = divmod(int(seconds), 60)
    return f"{m:02d}:{s:02d}"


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
