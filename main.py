#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path
from modules.ui import banner, menu, pause, clear
from modules.simulator import run_simulator

ROOT = Path(__file__).resolve().parent

def main():
    while True:
        clear()
        banner()
        menu()
        choice = input("\n\033[95mVALECRACK\033[0m \033[92m>\033[0m ").strip()
        if choice == "1":
            clear()
            banner()
            print("\033[96m4-digit sequence display\033[0m")
            print("The selected script prints 0000 through 9999 in order.")
            print("\033[90mLocal display only; no target or account is tested.\033[0m\n")
            try:
                subprocess.run([sys.executable, str(ROOT / "scripts" / "four_digit_demo.py")], check=False)
            except KeyboardInterrupt:
                print("\n\033[93mDisplay stopped.\033[0m")
            pause()
        elif choice == "2":
            run_simulator("digits6")
        elif choice == "3":
            run_simulator("letters4")
        elif choice == "4":
            run_simulator("custom")
        elif choice == "0":
            clear()
            print("\033[95mVALECRACK\033[0m")
            print("\033[96mSession closed.\033[0m")
            break
        else:
            print("\033[91mInvalid option.\033[0m")
            pause()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\033[93mStopped safely.\033[0m")
