from __future__ import annotations

import hashlib
import hmac
import json

from replay_lab.models.packet import Packet


class AuthModule:
    """HMAC-SHA256 based message authentication for simulated protocol messages."""

    def __init__(self, secret_key: str):
        self.secret_key = secret_key.encode("utf-8")

    def _canonical_packet_without_auth(self, packet: Packet) -> str:
        data = packet.to_dict()
        data.pop("authentication", None)
        return json.dumps(data, sort_keys=True, separators=(",", ":"))

    def generate_authentication(self, packet: Packet) -> str:
        payload = self._canonical_packet_without_auth(packet)
        return hmac.new(self.secret_key, payload.encode("utf-8"), hashlib.sha256).hexdigest()

    def verify_authentication(self, packet: Packet) -> bool:
        expected = self.generate_authentication(packet)
        return hmac.compare_digest(packet.authentication, expected)

    def sign_packet(self, packet: Packet) -> Packet:
        packet.authentication = self.generate_authentication(packet)
        return packet
