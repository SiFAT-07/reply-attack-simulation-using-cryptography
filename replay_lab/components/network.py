from __future__ import annotations

from replay_lab.models.packet import Packet


class NetworkChannel:
    def __init__(self):
        self.history: list[Packet] = []

    def transmit(self, packet: Packet) -> Packet:
        self.history.append(packet)
        print(f"[NETWORK] {packet.sender} -> {packet.receiver} | command={packet.command} | amount={packet.amount}")
        return packet

    def get_last_packet(self) -> Packet:
        if not self.history:
            raise ValueError("No packets have been transmitted yet.")
        return self.history[-1]

    def clear(self) -> None:
        self.history.clear()
