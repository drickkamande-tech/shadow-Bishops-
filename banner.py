
import os
import time

PURPLE = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
GREEN = "\033[92m"
RESET = "\033[0m"

def display_banner():
    os.system("clear")

    print(PURPLE + r"""
  ███████╗██████╗
  ██╔════╝██╔══██╗
  ███████╗██╔══██╗
  ╚════██║██║  ██║
  ███████║██████╔╝
  ╚══════╝╚═════╝
    """ + RESET)

    print(WHITE + "       SHADOW BISHOPS")
    print(CYAN + "       DNS REFLECTION")
    print(WHITE + "  DNS REFLECTION / AMPLIFICATION RESEARCH")
    print(PURPLE + "-" * 48 + RESET)

    checks = [
        "Python environment",
        "Scapy availability",
        "Socket availability",
        "DNS utilities",
        "Configuration inspection"
    ]

    for item in checks:
        print(GREEN + "[+] " + RESET + item)
        time.sleep(0.3)

    print(PURPLE + "-" * 48 + RESET)
    print(CYAN + "[ READY ] Startup display complete." + RESET)
    print(WHITE + "QUESTION EVERYTHING. FEAR NOTHING." + RESET)

if __name__ == "__main__":
    display_banner()
