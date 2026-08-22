# 7–10 Minute Classroom Presentation Script

## Part 1: Explain replay attack in 1 minute
A replay attack occurs when an attacker captures a valid message and later sends it again. The second message is not modified, and it does not require breaking encryption or stealing a password. The protocol fails because it does not verify freshness.

## Part 2: Show normal communication
Alice creates a transaction request with sender, receiver, amount, timestamp, nonce, and HMAC authentication.

## Part 3: Show Eve capturing the packet
Eve intercepts the packet on the simulated network and stores it in a local file.

## Part 4: Show the stored packet
The packet is displayed in JSON so the class can see the exact contents.

## Part 5: Replay the exact packet
Eve reuses the exact same packet without modification.

## Part 6: Show vulnerable server accepting the packet
Because the server checks HMAC but not freshness, the request is accepted again.

## Part 7: Enable nonce protection
The secure server records used nonces and rejects repeated values.

## Part 8: Replay same packet again
Eve sends the same captured packet to the secure server.

## Part 9: Show secure server rejecting it
The secure server detects the nonce already used and rejects the request.

## Part 10: Explain digital signatures
A valid digital signature proves integrity and authenticity, but not freshness. A replayed old signed message is still stale. Freshness checks such as a nonce or timestamp are required.

## Key takeaway
Authentication and integrity are necessary, but they do not guarantee freshness. Replay protection must be explicit.
