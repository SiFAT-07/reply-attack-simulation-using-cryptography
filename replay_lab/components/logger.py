from __future__ import annotations

from replay_lab.models.packet import Packet


class Logger:
    def __init__(self, prefix: str = "[LAB]"):
        self.prefix = prefix

    def section(self, title: str) -> None:
        print()
        print("=" * 58)
        print(f"{self.prefix} {title}")
        print("=" * 58)

    def info(self, text: str) -> None:
        print(f"[INFO] {text}")

    def success(self, text: str) -> None:
        print(f"[+] {text}")

    def warning(self, text: str) -> None:
        print(f"[!] {text}")

    def error(self, text: str) -> None:
        print(f"[-] {text}")

    def packet(self, packet: Packet) -> None:
        print("\nCaptured Packet:")
        print(packet.to_json())

    def summary(self, label: str, status: str, reason: str) -> None:
        print(f"[{label}] {status} -> {reason}")
