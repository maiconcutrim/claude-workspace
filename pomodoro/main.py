import os

from .config import COLORS, WORK_MIN, SHORT_BREAK_MIN, LONG_BREAK_MIN, SESSIONS_BEFORE_LONG
from .history import load_history, add_session
from .ui import c, show_stats, today_sessions
from .timer import run_timer
from .input import WINDOWS


def main():
    os.system("cls" if WINDOWS else "clear")
    history = load_history()
    session_count = 0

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
