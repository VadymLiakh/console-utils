"""Кольоровий вивід у консоль за допомогою ANSI-кодів."""

COLORS = {
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
}
RESET = "\033[0m"


def colorize(text, color):
    """Повертає текст, обгорнутий ANSI-кодом кольору."""
    return f"{COLORS[color]}{text}{RESET}"
