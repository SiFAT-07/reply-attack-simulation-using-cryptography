from __future__ import annotations

import json
import time
from pathlib import Path

from replay_lab.components.attacker import Eve
from replay_lab.components.client import Alice
from replay_lab.components.logger import Logger
from replay_lab.components.network import NetworkChannel
from replay_lab.components.replay_detection import ReplayDetector
from replay_lab.components.server import Server
from replay_lab.crypto.auth import AuthModule
from replay_lab.models.packet import Packet


class ReplayAttackSimulation:
    def __init__(self):
        self.logger = Logger("[REPLAY-LAB]")
        self.secret_key = "University_CS_Secret_2026"
        self.auth_module = AuthModule(self.secret_key)
        self.channel = NetworkChannel()
        self.alice = Alice("Alice", self.auth_module)
        self.eve = Eve("Eve")

    def prompt_transaction(self) -> tuple[str, str, str, int, str]:
        print("\n==================================================")
        print("User Input: Transaction Details")
        print("==================================================")

        sender = input("Sender name: ").strip() or "Alice"
        receiver = input("Receiver name: ").strip() or "Server"
        command = (input("Command [TRANSFER]: ").strip() or "TRANSFER").upper()

        while True:
            try:
                amount = int(input("Amount: ").strip() or "1000")
                if amount > 0:
                    break
                print("Amount must be positive.")
            except ValueError:
                print("Please enter a valid integer amount.")

        nonce = input("Nonce value: ").strip() or f"nonce-{int(time.time())}"
        return sender, receiver, command, amount, nonce

    def simulate_single_mode(self, defense_enabled: bool, sender: str, receiver: str, command: str, amount: int, nonce: str) -> None:
        self.logger.section(f"SCENARIO: {'SECURE MODE' if defense_enabled else 'VULNERABLE MODE'}")
        print(f"[SETUP] Defense mechanism: {'ON (nonce freshness check enabled)' if defense_enabled else 'OFF (no freshness check)'}")

        server = Server(
            name="Server",
            auth_module=self.auth_module,
            replay_detector=ReplayDetector(),
            vulnerable=not defense_enabled,
        )

        print("\n[STEP 1] Alice creates a valid transaction request.")
        packet = Packet(
            sender=sender,
            receiver=receiver,
            command=command,
            amount=amount,
            nonce=nonce,
            timestamp=time.time(),
        )
        packet = self.alice.auth_module.sign_packet(packet)
        print(f"[ALICE] Packet created: {packet.to_json()}")

        print("\n[STEP 2] Alice sends the packet to the network channel.")
        self.channel.transmit(packet)

        print("\n[STEP 3] Eve intercepts the packet on the network.")
        eve_packet = self.eve.intercept(packet)
        self.eve.store_packet(eve_packet)
        print(f"[EVE] Captured packet stored locally at {Path('captured_packet.json').resolve()}")

        print("\n[STEP 4] The legitimate packet is sent to the server.")
        result_1 = server.receive(packet)
        print(f"[RESULT] First delivery: {'ACCEPTED' if result_1['valid'] else 'REJECTED'} | {result_1['reason']}")

        print("\n[STEP 5] Eve replays the exact captured packet later.")
        replay_packet = self.eve.captured_packets[-1]
        print("[EVE] Loading previously captured packet...")
        print("[EVE] No modification performed on the packet.")
        print("[EVE] Replaying the exact captured packet to the server...")

        result_2 = server.receive(replay_packet)
        print(f"\n[RESULT] Replay attempt: {'ACCEPTED' if result_2['valid'] else 'REJECTED'} | {result_2['reason']}")

        if defense_enabled:
            if result_2["valid"]:
                print("\n[SECURITY] Unexpected behavior: the secure server accepted the replayed packet.")
            else:
                print("\n[SECURITY] Replay prevented successfully. Nonce freshness check blocked the old packet.")
        else:
            if result_2["valid"]:
                print("\n[SECURITY] Replay succeeded because the server skipped freshness validation.")
            else:
                print("\n[SECURITY] Replay failed unexpectedly even though freshness was disabled.")

    def run(self):
        self.logger.section("REPLAY ATTACK LAB")
        print("This is a local, educational replay-attack simulation.")
        print("No real websites, accounts, or external systems are involved.")
        print("The packet is captured and replayed inside the simulation only.")

        sender, receiver, command, amount, nonce = self.prompt_transaction()

        while True:
            mode = input("Defense mode: 1 = OFF (vulnerable), 2 = ON (secure), 3 = RUN BOTH: ").strip() or "3"
            if mode in {"1", "2", "3"}:
                break
            print("Invalid option. Enter 1, 2, or 3.")

        if mode == "1":
            self.simulate_single_mode(False, sender, receiver, command, amount, nonce)
        elif mode == "2":
            self.simulate_single_mode(True, sender, receiver, command, amount, nonce)
        else:
            self.simulate_single_mode(False, sender, receiver, command, amount, nonce)
            print("\n" + "=" * 58)
            print("SWITCHING TO THE SECURE MODE COMPARISON")
            print("=" * 58)
            self.simulate_single_mode(True, sender, receiver, command, amount, nonce)

        print("\n==================================================")
        print("ATTACK ANALYSIS SUMMARY")
        print("==================================================")
        print("1. Eve captured a previously valid packet, not a forged one.")
        print("2. The packet was replayed exactly as captured; no modification was made.")
        print("3. The vulnerable server accepted the replay because it checked authentication but not freshness.")
        print("4. The secure server rejected the replay because a nonce had already been accepted once.")
        print("5. Authentication and integrity are not the same as freshness.")
        print("6. Use a nonce, timestamp, or sequence number to prevent replays.")

        saved_path = Path("captured_packet.json")
        saved_path.write_text(json.dumps(self.eve.captured_packets[-1].to_dict(), indent=2, sort_keys=True), encoding="utf-8")
        print(f"\n[+] Final captured packet saved to {saved_path.resolve()}")


if __name__ == "__main__":
    simulation = ReplayAttackSimulation()
    simulation.run()
