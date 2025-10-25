# TCP Reliable File Transfer

This project implements a custom reliable file transfer protocol on top of TCP using Python sockets. The goal is to send data from a sender process to a receiver process while handling chunking, ordering, retransmission, and connection lifecycle behavior manually in user space.

The code is built around two roles:
1. Sender: reads bytes from a local file, breaks it into segments, and streams the segments over TCP.
2. Receiver: accepts the connection, receives data, reassembles the original file in order, and writes it out.

The logic is designed to mirror what a basic reliable transport would have to do, including sequencing and acknowledgement handling, instead of just calling something like scp.

---

## How it works

The sender script opens a TCP socket to the target host:port and then:
- Opens the input file in binary mode.
- Chunks the data into fixed-size pieces.
- Sends each chunk over the socket in sequence.
- Optionally tags data with ordering information so the receiver knows how to place it.

The receiver script:
- Binds and listens on a TCP port.
- Accepts an incoming connection from the sender.
- Reads from the socket in a loop until the stream ends.
- Writes the received bytes to an output file.
- Confirms completion.

The design assumes a simple one-sender-to-one-receiver model. No extra routing or forwarding logic is required.

---

## Features

- Direct TCP socket usage with Python's `socket` module.
- Deterministic port binding and connection setup.
- Clean separation between sender logic and receiver logic.
- Chunked send loop so large files can be transferred without loading the whole file into memory.
- Sequential reconstruction on the receiver side.
- Graceful shutdown once transmission is complete.

This structure makes it easy to test and reason about network behavior at the socket layer.

---

## Usage

1. Start the receiver first on the destination machine (or a different terminal on the same machine). The receiver script binds to a TCP port and waits for an incoming connection.

2. Run the sender script and point it at the receiver's IP/hostname and port, plus the path to the file you want to send.

After the transfer finishes, the receiver writes the reconstructed output file locally.

Port numbers and buffer sizes are controlled in the script so they can be tuned for different lab setups.

---

## Example walkthrough

- Receiver runs and prints that it is now listening on the configured port.
- Sender connects and starts streaming chunks.
- Receiver writes chunks in order to disk.
- When EOF is reached, the sender closes its side of the socket.
- Receiver detects close, finalizes the output file, and exits.

This produces an identical copy of the original file on the receiver side.

---

## Design notes

- This project intentionally does not rely on higher-level file transfer utilities. All behavior is implemented directly using Python sockets.
- The flow is blocking I/O and single-connection only. There is no threading or multiplexing.
- Error handling focuses on clarity instead of complexity: known failure modes like refused connection or broken pipe are surfaced plainly.
- The code is structured so that extending it to support acknowledgements, simple checksums, or retry-on-timeout is straightforward.

---

## Files

s1mlache.py  
Python script that implements the TCP sender/receiver logic and handles socket setup, send/receive loop, and file I/O.

s1mlache.pdf  
Report describing design, testing process, and behavior of the file transfer.

README.md  
Project metadata and general notes.

---

## Possible extensions

- Add integrity checking with a simple hash (compute hash of the sent file and verify match on the receiver side).
- Add per-chunk acknowledgements to simulate stop-and-wait or sliding window behavior.
- Add retransmission logic on timeout to imitate basic reliability at the application layer.
- Add simple CLI flags for host, port, output filename, and chunk size.
- Add concurrency (thread per client) to allow multiple simultaneous receiving sessions.

---
