import os


def set_terminal_size(cols: int = 100, lines: int = 30) -> None:
    os.system(f"printf '\\e[8;{lines};{cols}t'")


def main() -> None:
    set_terminal_size()
    print("Welcome to the Dark Cave!")


if __name__ == "__main__":
    main()
