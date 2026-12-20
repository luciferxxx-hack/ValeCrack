import os

PINK = "\033[95m"
GREEN = "\033[92m"
CYAN = "\033[96m"
WHITE = "\033[97m"
DIM = "\033[90m"
RESET = "\033[0m"

def clear():
    os.system("clear" if os.name != "nt" else "cls")

def banner():
    print(PINK + r"""
██╗   ██╗ █████╗ ██╗     ███████╗
██║   ██║██╔══██╗██║     ██╔════╝
██║   ██║███████║██║     █████╗
╚██╗ ██╔╝██╔══██║██║     ██╔══╝
 ╚████╔╝ ██║  ██║███████╗███████╗
  ╚═══╝  ╚═╝  ╚═╝╚══════╝╚══════╝
""" + RESET)
    print(CYAN + "             VALECRACK  v1.0" + RESET)
    print(WHITE + "       Candidate Display Simulator" + RESET)
    print(DIM + "       Independent terminal utility" + RESET)
    print()

def menu():
    entries = [
        ("01", "4-digit candidate sequence"),
        ("02", "6-digit candidate sequence"),
        ("03", "4-letter lowercase sequence"),
        ("04", "Custom display settings"),
        ("00", "Exit VALECRACK"),
    ]
    for number, label in entries:
        print(f"{GREEN}[{number}]{RESET} - {WHITE}{label}{RESET}")

def pause():
    input(f"\n{DIM}Press Enter to return...{RESET}")
