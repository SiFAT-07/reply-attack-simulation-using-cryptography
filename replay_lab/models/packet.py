from __future__ import annotations

from dataclasses import asdict, dataclass
import json
from pathlib import Path
from typing import Any


@dataclass
class Packet:
    sender: str
    receiver: str
    command: str
    amount: int
    nonce: str
    timestamp: float
    authentication: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), sort_keys=True)

    def save_to_file(self, path: str | Path) -> str:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        payload = self.to_dict()
        target.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
        return str(target)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Packet":
        return cls(
            sender=data["sender"],
            receiver=data["receiver"],
            command=data["command"],
            amount=int(data["amount"]),
            nonce=data["nonce"],
            timestamp=float(data["timestamp"]),
            authentication=data.get("authentication", ""),
        )

    @classmethod
    def from_json(cls, payload: str) -> "Packet":
        return cls.from_dict(json.loads(payload))
