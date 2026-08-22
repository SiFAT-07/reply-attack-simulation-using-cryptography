from __future__ import annotations

from replay_lab.crypto.auth import AuthModule
from replay_lab.models.packet import Packet


class Alice:
    def __init__(self, name: str, auth_module: AuthModule):
        self.name = name
        self.auth_module = auth_module

    def create_transfer_packet(self, receiver: str, amount: int, nonce: str) -> Packet:
        packet = Packet(
            sender=self.name,
            receiver=receiver,
            command="TRANSFER",
            amount=amount,
            nonce=nonce,
            timestamp=0.0,
        )
        packet.timestamp = __import__("time").time()
        packet = self.auth_module.sign_packet(packet)
        return packet

    def send(self, packet: Packet, channel):
        return channel.transmit(packet)
