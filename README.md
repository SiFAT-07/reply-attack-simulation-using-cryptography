# Replay Attack Simulation Lab

This project is a controlled, local educational simulation of a replay attack in a computer security course. It models a realistic communication flow in which a legitimate client sends an authenticated request, an attacker captures the exact packet, and later replays that previously valid packet.

## Objectives

- Demonstrate a replay attack using an actual captured packet.
- Show how authentication and integrity can succeed while freshness is still missing.
- Compare vulnerable and secure server behavior.
- Explain why nonces prevent replay attacks.
- Connect the concept to digital signatures and real-world security protocols.

## Local educational environment

This simulation does not interact with any external website, network, device, or account. It only runs on the local machine and uses a simulated network channel and packet objects.

## Project structure

```text
replay_lab/
├── __init__.py
├── components/
│   ├── attacker.py
│   ├── client.py
│   ├── logger.py
│   ├── network.py
│   ├── replay_detection.py
│   └── server.py
├── crypto/
│   └── auth.py
├── models/
│   └── packet.py
└── utils/
    └── __init__.py
simulate_replay_attack.py
captured_packet.json
requirements.txt
report.md
presentation_script.md
```

## Requirements

The project uses the Python standard library only. No external dependencies are required.

```text
# requirements.txt
# No third-party packages required
```

## Run the simulation

From the project directory:

```bash
python simulate_replay_attack.py
```

## Example output highlights

```text
==================================================
REPLAY ATTACK LAB
==================================================
[SERVER] Authentication valid.
[SERVER] Vulnerable mode: freshness check disabled.
[SERVER] Processed transfer of 1000 units from Alice to Server.

[RESULT] ACCEPTED -> Transaction accepted.

[EVE] Intercepting packet from Alice to Server...
[EVE] Storing a copy of the exact packet locally...

[SERVER] Authentication valid.
[SERVER] Vulnerable mode: freshness check disabled.
[RESULT] ACCEPTED -> Transaction accepted.

[SERVER] Authentication valid.
[SERVER] Nonce already used.
[RESULT] REJECTED -> Replay detected: nonce was previously used.
```

## Important security concept

This project distinguishes between:

- Confidentiality: prevents unauthorized reading.
- Integrity: detects modification.
- Authentication: proves the sender or message origin.
- Freshness: ensures the message is new and not replayed.

A replay attack is successful when a previously valid message is accepted again. This can happen even when the message is authentic and unmodified.

## About the cryptography

The simulation uses HMAC-SHA256, which is a standard message authentication mechanism. It proves that the packet came from someone with the shared secret key and was not altered in transit. However, HMAC alone does not guarantee freshness.

For a secure protocol, the server must also enforce a freshness check such as a nonce, timestamp, or sequence number.

## Security note

The educational simulation intentionally creates a vulnerable server mode to illustrate the issue. This is not a real production server; it is designed only for classroom teaching and safe local experimentation.

## Report topics

The project includes report guidance and a presentation script in the docs folder.
