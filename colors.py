import os

os.system("")  # enables ANSI colors on Windows terminals


class Color:
    """Solid, bold ANSI styling for the terminal."""
    BOLD, RESET = "\033[1m", "\033[0m"
    RED, GREEN, YELLOW = "\033[91m", "\033[92m", "\033[93m"
    BLUE, MAGENTA, CYAN = "\033[94m", "\033[95m", "\033[96m"
    BG_BLUE = "\033[44m\033[97m"

    @classmethod
    def paint(cls, text, color):
        return f"{cls.BOLD}{color}{text}{cls.RESET}"

    @classmethod
    def banner(cls, text):
        print("\n" + cls.paint(f"{text:^60}", cls.BG_BLUE))

    @classmethod
    def success(cls, text):
        print(cls.paint(f"✔ {text}", cls.GREEN))

    @classmethod
    def error(cls, text):
        print(cls.paint(f"✘ {text}", cls.RED))

    @classmethod
    def ask(cls, label):
        return input(cls.paint(f"➤ {label}: ", cls.YELLOW)).strip()

    @classmethod
    def table(cls, headers, rows):
        if not rows:
            print(cls.paint("No records found.", cls.MAGENTA))
            return
        rows = [[str(v) for v in row] for row in rows]
        widths = [max(map(len, col)) for col in zip(headers, *rows)]
        line = cls.paint("+" + "+".join("-" * (w + 2) for w in widths) + "+", cls.BLUE)
        bar = cls.paint("|", cls.BLUE)

        def render(values, color):
            cells = (cls.paint(f" {v:<{w}} ", color) for v, w in zip(values, widths))
            print(bar + bar.join(cells) + bar)

        print(line)
        render(headers, cls.CYAN)
        print(line)
        for row in rows:
            render(row, cls.GREEN)
        print(line)
