# Replay Attack Simulation Report

## 1. Title
Replay Attack Simulation in a Local Security Laboratory

## 2. Abstract
This report presents a controlled local simulation of a replay attack in a computer security assignment. The project models a legitimate transaction, captures the packet with an attacker, stores the exact packet, replays it against a vulnerable server, and compares the result to a secure server using nonce-based freshness checking.

## 3. Introduction
Replay attacks are a common threat in security protocols. They rely on a previously valid message being accepted again, even though the message itself is not new. This project demonstrates that message authentication alone is not enough; freshness must also be enforced.

## 4. Background
Network protocols often rely on integrity and authentication checks such as HMAC or digital signatures. These provide assurance that the message is authentic and unmodified. However, a valid old message may still be dangerous if the protocol does not verify that it is fresh.

## 5. Replay Attack Theory
A replay attack works by reusing a previously valid packet. Because the packet remains valid according to authentication rules, the server may accept it again. This can lead to duplicate transactions, unauthorized actions, or stale session reuse.

## 6. Threat Model
Alice sends a transaction request to a server. Eve eavesdrops on the network, captures the exact packet, stores it locally, and later replays it. The vulnerable server verifies integrity but ignores freshness, allowing re-execution.

## 7. Communication Protocol
The packet includes sender, receiver, command, amount, nonce, timestamp, and HMAC authentication. The simulation models actual packet serialization into JSON and local storage.

## 8. Vulnerable Protocol
In vulnerable mode, the server checks only HMAC validity and accepts the message without nonce reuse validation. This illustrates the classic flaw.

## 9. Attack Methodology
Eve intercepts an authenticated message, saves the exact packet, and later resends it. No cryptographic breaking or password theft is required.

## 10. Packet Capture and Replay
The packet is stored as JSON in a local file. When replayed, the same exact packet is used. The scenario intentionally avoids any message mutation.

## 11. Secure Protocol
The secure server records previously used nonces and rejects any request with a stale or repeated nonce. This adds freshness to the protocol.

## 12. Nonce-Based Replay Protection
A nonce is a unique value associated with a specific message. Once accepted, it is recorded. If the same nonce appears again, the server can reject the attempt.

## 13. Simulation Implementation
The project is implemented in Python with separate modules for Alice, Eve, the network, authentication, servers, and replay detection.

## 14. Experimental Results
The four experiments show that a legitimate request is accepted, a replay succeeds against a vulnerable server, a fresh request is accepted by the secure server, and the same replayed packet is rejected by the secure server.

## 15. Security Analysis
Attackers can exploit the difference between integrity/authentication and freshness. A valid message can still be stale.

## 16. Relation to Digital Signature
A digital signature proves the message was signed by the corresponding private key. However, it does not prove that the message is new. Freshness checks are still required.

## 17. Limitations
This is an educational simulation and intentionally simplifies real protocols. It does not include real cryptographic key management, distributed sessions, or production-grade network semantics.

## 18. Conclusion
Replay attacks are dangerous because they exploit time validity rather than cryptographic weakness. Freshness controls such as nonces are essential for secure protocol design.

## 19. References
1. Stallings, W. Cryptography and Network Security.
2. Kaufman, Perlman, and Speciner. Network Security: Private Communication in a Public World.
3. National Institute of Standards and Technology (NIST), Digital Signature Standard.
4. RFC 2104 (HMAC: Keyed-Hashing for Message Authentication).
