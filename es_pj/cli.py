"""Simple command-line interface for the esPJ application."""
from __future__ import annotations

import getpass
from typing import Callable

from .auth import authenticate, format_permissions


def print_banner() -> None:
    print("=" * 60)
    print("Selamat datang di aplikasi esPJ")
    print("Silakan login untuk melanjutkan")
    print("=" * 60)


def login_flow(input_func: Callable[[str], str] = input) -> None:
    """Handle the login flow for the esPJ CLI."""

    print_banner()
    username = input_func("Username: ")
    # Use getpass when running interactively, otherwise fall back to input_func.
    try:
        password = getpass.getpass("Password: ")
    except (EOFError, KeyboardInterrupt):
        password = input_func("Password: ")

    user = authenticate(username, password)
    if not user:
        print("\nLogin gagal. Username atau password salah.\n")
        return

    print("\nLogin berhasil!\n")
    print(f"Selamat datang, {user.username} - {user.role.name}")
    print(user.description)
    print("\nHak akses yang tersedia:")
    print(format_permissions(user.role.permissions))
    print("\nGunakan hak akses sesuai kewenangan Anda.")


if __name__ == "__main__":
    login_flow()
