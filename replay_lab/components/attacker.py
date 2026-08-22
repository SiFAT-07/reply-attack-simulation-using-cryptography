from __future__ import annotations

import json
from pathlib import Path

from replay_lab.models.packet import Packet


class Eve:
    def __init__(self, name: str = "Eve"):
        self.name = name
        self.captured_packets: list[Packet] = []
        self.capture_path = Path("captured_packet.json")

    def intercept(self, packet: Packet) -> Packet:
        print(f"[EVE] Intercepting packet from {packet.sender} to {packet.receiver}...")
        self.captured_packets.append(packet)
        return packet

    def store_packet(self, packet: Packet) -> str:
        print("[EVE] Storing a copy of the exact packet locally...")
        path = self.capture_path
        path.write_text(json.dumps(packet.to_dict(), indent=2, sort_keys=True), encoding="utf-8")
        print(f"[EVE] Packet saved to {path.resolve()}")
        return str(path)

    def forward(self, packet: Packet, server):
        print(f"[EVE] Forwarding original packet to server.")
        server.receive(packet)
        return packet

    def replay_captured_packet(self, server):
        if not self.captured_packets:
            raise ValueError("Eve has no captured packet to replay.")
        packet = self.captured_packets[-1]
        print("[EVE] Loading previously captured packet...")
        print("[EVE] Original packet loaded with no modification.")
        print("[EVE] Replaying the exact captured packet to the server...")
        server.receive(packet)
        return packet
