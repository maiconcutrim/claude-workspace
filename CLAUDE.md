# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the app

```bash
python -m pomodoro
```

No dependencies beyond the Python standard library.

## Architecture

Modular TUI application under `pomodoro/`. Each file has a single responsibility:

- **[config.py](pomodoro/config.py)**: Constants (`WORK_MIN`, `SHORT_BREAK_MIN`, `LONG_BREAK_MIN`, `SESSIONS_BEFORE_LONG`, `COLORS`, `HISTORY_FILE`). Edit here to change timer durations.
- **[history.py](pomodoro/history.py)**: Persistence — `load_history()`, `save_history()`, `add_session()`, `today_sessions()`. Only completed `"done"` work sessions increment `total_work_minutes`.
- **[input.py](pomodoro/input.py)**: Cross-platform keyboard input — `kbhit_nonblock()` / `read_key()` branch on `WINDOWS` (detected at import via `msvcrt`).
- **[ui.py](pomodoro/ui.py)**: Display helpers — `c()` (colorize), `beep()`, `progress_bar()`, `format_time()`, `show_stats()`.
- **[timer.py](pomodoro/timer.py)**: `run_timer()` — core countdown loop. Redraws screen every 0.5 s via ANSI codes. Returns `"done"`, `"skip"`, or `"quit"`. On POSIX, sets stdin to `cbreak` mode for the duration.
- **[main.py](pomodoro/main.py)**: `main()` — orchestrates the work→break cycle. `session_count % SESSIONS_BEFORE_LONG == 0` triggers the long break.

## Customization

Edit the constants at the top of [pomodoro/config.py](pomodoro/config.py) to change timer durations.
