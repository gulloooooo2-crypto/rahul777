#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import time


# =========================
# CONFIG
# =========================

CorrectUsername = "AN"
CorrectPassword = "NA"


# =========================
# LOGO
# =========================

logo1 = """
+---------------------+
|       RAHUL         |
|        HERO         |
+---------------------+
"""

logo2 = logo1


# =========================
# FUNCTIONS
# =========================

def clear():
    os.system("clear" if os.name != "nt" else "cls")


def banner():
    print(logo1)
    print("\033[1;96m---------------- RAHUL HERO ----------------\033[0m")
    print("\033[1;92mAUTHOR : RAHUL HERO\033[0m")
    print("\033[1;96m---------------------------------------------\033[0m")
    print()


def login():
    while True:
        clear()
        banner()

        username = input("Tool Username: ")
        password = input("Tool Password: ")

        if username == CorrectUsername and password == CorrectPassword:
            print("\nLogin successful!")
            time.sleep(1)
            return True

        print("\nWrong username or password.")
        choice = input("Try again? (y/n): ").lower()

        if choice != "y":
            return False


def menu():
    while True:
        clear()
        print(logo2)

        print("[1] Start Demo")
        print("[2] About")
        print("[3] Exit")

        choice = input("\nChoose: ")

        if choice == "1":
            print("\nDemo started successfully.")
            print("This is a safe local demonstration.")
            input("\nPress Enter to go back...")

        elif choice == "2":
            print("\nRAHUL HERO Python 3 Demo")
            print("Created for learning Python syntax and menus.")
            input("\nPress Enter to go back...")

        elif choice == "3":
            print("\nThanks for using the program.")
            sys.exit(0)

        else:
            print("\nInvalid choice.")
            time.sleep(1)


# =========================
# MAIN
# =========================

if __name__ == "__main__":
    if login():
        menu()
    else:
        print("Goodbye!") 