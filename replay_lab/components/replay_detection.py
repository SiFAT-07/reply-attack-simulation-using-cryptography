from __future__ import annotations


class ReplayDetector:
    def __init__(self):
        self.used_nonces: set[str] = set()

    def record_nonce(self, nonce: str) -> None:
        self.used_nonces.add(nonce)

    def is_replay(self, nonce: str) -> bool:
        return nonce in self.used_nonces

    def clear(self) -> None:
        self.used_nonces.clear()
