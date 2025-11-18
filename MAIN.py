#!/usr/bin/env python3
import os
import sys
import subprocess
import urllib.request

# ------------------------------------------------------------
# PROGRAM NAME (pas aan naar je gewenste naam)
# ------------------------------------------------------------
PROGRAM_NAME = "mycli"
VERSION = "1.0.0"
# ------------------------------------------------------------


def cmd_netinfo():
    print("== Network Information ==")

    local_ips = subprocess.getoutput("hostname -I").strip().split()
    print("Local IPs:")
    if local_ips:
        for ip in local_ips:
            print("  -", ip)
    else:
        print("  none")

    try:
        public_ip = urllib.request.urlopen("https://api.ipify.org", timeout=4).read().decode()
    except Exception:
        public_ip = "Unavailable"

    print("Public IP:", public_ip)


def cmd_update():
    script_dir = os.path.dirname(os.path.realpath(__file__))
    print(f"Updating {PROGRAM_NAME} from Git in:", script_dir)

    try:
        result = subprocess.run(
            ["git", "pull"],
            cwd=script_dir,
            capture_output=True,
            text=True
        )
        print(result.stdout)
        print("Update complete.")
    except Exception as e:
        print("Update failed:", e)


def cmd_help():
    print(f"""
{PROGRAM_NAME} – commandline utility

USAGE:
  {PROGRAM_NAME} help
  {PROGRAM_NAME} update
  {PROGRAM_NAME} netinfo

COMMANDS:
  help        Show this help message
  update      Update this tool from GitHub
  netinfo     Show local + public IP information
""")


def main():
    if len(sys.argv) < 2:
        cmd_help()
        return

    command = sys.argv[1].lower()

    commands = {
        "help": cmd_help,
        "update": cmd_update,
        "netinfo": cmd_netinfo
    }

    if command not in commands:
        print("Unknown command:", command)
        cmd_help()
        return

    commands[command]()


if __name__ == "__main__":
    main()
