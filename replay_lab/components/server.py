from __future__ import annotations

from replay_lab.crypto.auth import AuthModule
from replay_lab.components.replay_detection import ReplayDetector
from replay_lab.models.packet import Packet


class Server:
    def __init__(self, name: str, auth_module: AuthModule, replay_detector: ReplayDetector | None = None, vulnerable: bool = False):
        self.name = name
        self.auth_module = auth_module
        self.replay_detector = replay_detector or ReplayDetector()
        self.vulnerable = vulnerable
        self.received_packets: list[Packet] = []
        self.account_balance = 5000
        self.accepted_requests: list[Packet] = []

    def receive(self, packet: Packet) -> dict:
        self.received_packets.append(packet)
        print(f"\n[SERVER] Received packet from {packet.sender} for {packet.receiver}.")
        result = self.verify(packet)
        if result["valid"]:
            return self.process(packet)
        return result

    def verify(self, packet: Packet) -> dict:
        auth_ok = self.auth_module.verify_authentication(packet)
        if not auth_ok:
            return {"valid": False, "reason": "Authentication failed."}

        print("[SERVER] Authentication valid.")

        if self.vulnerable:
            print("[SERVER] Vulnerable mode: freshness check disabled.")
            return {"valid": True, "reason": "Packet accepted without freshness validation."}

        nonce = packet.nonce
        if self.replay_detector.is_replay(nonce):
            print("[SERVER] Nonce already used.")
            return {"valid": False, "reason": "Replay detected: nonce was previously used."}

        self.replay_detector.record_nonce(nonce)
        return {"valid": True, "reason": "Freshness validated."}

    def process(self, packet: Packet) -> dict:
        if packet.command == "TRANSFER":
            if packet.amount <= 0:
                return {"valid": False, "reason": "Invalid transfer amount."}
            self.account_balance -= packet.amount
            self.accepted_requests.append(packet)
            print(f"[SERVER] Processed transfer of {packet.amount} units from {packet.sender} to {packet.receiver}.")
            return {"valid": True, "reason": "Transaction accepted."}

        return {"valid": False, "reason": "Unsupported command."}
