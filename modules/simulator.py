import itertools
import string
import time
from .ui import clear, banner, pause, GREEN, CYAN, WHITE, DIM, RESET, PINK

MODES = {
    "digits6": ("0123456789", 6, "6-digit sequence"),
    "letters4": (string.ascii_lowercase, 4, "4-letter lowercase sequence"),
}

def ask_int(prompt, default, low, high):
    raw = input(f"{CYAN}{prompt} [{default}]: {RESET}").strip()
    if not raw:
        return default
    try:
        value = int(raw)
        if low <= value <= high:
            return value
    except ValueError:
        pass
    print(f"\033[91mEnter a number from {low} to {high}.\033[0m")
    return ask_int(prompt, default, low, high)

def run_simulator(mode):
    clear()
    banner()
    if mode == "custom":
        print(f"{WHITE}Custom display settings{RESET}\n")
        print("Choose a sequence type:")
        print(f"{GREEN}[1]{RESET} Digits (6 characters)")
        print(f"{GREEN}[2]{RESET} Lowercase letters (4 characters)")
        pick = input(f"\n{CYAN}Type [1-2]: {RESET}").strip()
        mode = {"1": "digits6", "2": "letters4"}.get(pick)
        if not mode:
            print("\033[91mInvalid selection.\033[0m")
            pause()
            return
    alphabet, width, label = MODES[mode]
    total = len(alphabet) ** width
    print(f"{CYAN}Mode:{RESET} {label}")
    print(f"{CYAN}Possible combinations:{RESET} {total:,}")
    print(f"\n{DIM}Display-only simulation. No password, account, device, file, or service is tested.{RESET}\n")
    limit = ask_int("How many candidates to display", 100, 1, 10000)
    delay_ms = ask_int("Delay between lines in milliseconds", 20, 0, 1000)
    print(f"\n{GREEN}Starting local sequence... Press Ctrl+C to stop.{RESET}\n")
    started = time.time()
    shown = 0
    try:
        for chars in itertools.product(alphabet, repeat=width):
            candidate = "".join(chars)
            shown += 1
            print(f"{PINK}[{shown:05d}]{RESET}  {WHITE}{candidate}{RESET}")
            if shown >= limit:
                break
            if delay_ms:
                time.sleep(delay_ms / 1000)
    except KeyboardInterrupt:
        print(f"\n{DIM}Stopped by user.{RESET}")
    elapsed = max(time.time() - started, 0.000001)
    print(f"\n{CYAN}Display complete{RESET}")
    print(f"{WHITE}Lines shown:{RESET} {shown:,}")
    print(f"{WHITE}Average rate:{RESET} {shown / elapsed:.1f} lines/sec")
    pause()
