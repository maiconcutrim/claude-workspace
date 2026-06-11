import sys

try:
    import msvcrt
    WINDOWS = True
except ImportError:
    import tty
    import termios
    WINDOWS = False


def kbhit_nonblock():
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
