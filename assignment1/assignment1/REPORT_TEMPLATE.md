# CS 352 Internet Technology - Project 1 Report

**Student Name:** [YOUR NAME HERE]  
**NetID:** [YOUR NETID HERE]  
**Partner Name:** [PARTNER NAME HERE - if working in team of 2]  
**Partner NetID:** [PARTNER NETID HERE]  
**Server Port Used:** 50007  
**Date:** October 3, 2025

---

## 1. Team Details

**Team Members:**
- Name: [Your Full Name], NetID: [your_netid]
- Name: [Partner Full Name], NetID: [partner_netid] (if applicable)

**Server Port Number Used:** 50007

---

## 2. Collaboration

**Collaborators:** [List anyone you worked with or discussed the project with]

**Resources Consulted:**
- Python socket documentation: https://docs.python.org/3/library/socket.html
- Wireshark User Guide: https://www.wireshark.org/docs/
- Course lecture slides on TCP socket programming
- [Any other resources]

**Aspects of Collaboration:**
- Discussed socket programming concepts with [person/group]
- Consulted TAs during office hours for [specific issue]
- Used online resources for [specific topic]

---

## 3. Implementation Details

### Code Structure

**server.py:**
- Creates TCP socket and binds to port 50007
- Listens for incoming connections
- Sends "Welcome to CS 352!" message upon connection
- Receives messages from client
- Processes each message by:
  1. Swapping case (upper ↔ lower)
  2. Reversing the string
- Sends processed message back to client
- Writes output to `out-proj.txt`

**client.py:**
- Creates TCP socket
- Connects to server on localhost:50007
- Receives welcome message
- Reads each line from `in-proj.txt`
- Sends each line to server
- Receives and displays processed response
- Shows transformation for verification

### Testing Results

Successfully processed 4 lines from input file:
```
Input:  "Eva, This Prof is amazing"
Output: "GNIZAMA SI FORp SIHt ,AVe"

Input:  "Jets hardly win in any given year"
Output: "RAEY NEVIG YNA NI NIW YLDRAH STEj"

Input:  "Madam In Eden, I'm Adam"
Output: "MADa M'i ,NEDe Ni MADAm"

Input:  "a socket needs IP address and port"
Output: "TROP DNA SSERDDA pi SDEEN TEKCOS A"
```

✓ All outputs match expected results in `out-proj.txt`

---

## 4. Packet Capture Analysis

### Part A: Protocol Basics

**1. What transport-layer protocol is used in your capture?**

Answer: TCP (Transmission Control Protocol)

Explanation: The code uses `socket.SOCK_STREAM` which creates a TCP socket. TCP is a connection-oriented, reliable transport protocol.

---

**2. What port number did the server use?**

Answer: 50007

Explanation: The server binds to port 50007 as specified in `server.py`.

---

**3. What ephemeral port did the client use?**

**In part1 (loopback):** 49224

**In part2 (network):** [FILL IN - Find in Wireshark by looking at source port of client packets]

Explanation: Ephemeral ports are randomly assigned by the operating system, typically in the range 49152-65535 on Windows or 32768-60999 on Linux. In part1, the client used port 49224 as shown in the SYN packet (Frame 1805).

*To find: In Wireshark, look at any packet from client → server and check the Source Port field.*

---

**4. What interface was used when you ran C&S on the same machine (rlab5)?**

Answer: Adapter for loopback traffic capture (\Device\NPF_Loopback)

Explanation: This is the Npcap loopback adapter on Windows that captures localhost traffic (127.0.0.1). The encapsulation type is NULL/Loopback.

*To find: In Wireshark, go to Statistics → Capture File Properties, check "Interface" field*

---

**5. What interface was used when you ran C&S on different machines (client on rlab5)?**

Answer: [FILL IN based on your capture]
- Windows: Typically "Ethernet" or "Wi-Fi" adapter
- Linux: "eth0", "ens33", or "wlan0"

*To find: In Wireshark, Statistics → Capture File Properties*

---

### Part B: Application Layer

**6. In part1, which packet carries the "Welcome to CS 352!" message? How many bytes of payload are in that packet?**

Answer: Frame 1808

Packet Number: Frame 1808
Payload Bytes: 19 bytes

Explanation: Frame 1808 contains the welcome message "Welcome to CS 352!" sent from server to client. The message is 19 characters long (including spaces and punctuation), which equals 19 bytes of TCP payload.

*To find in Wireshark:*
1. Use display filter: `tcp contains "Welcome to CS 352!"`
2. Click on the packet
3. Look at frame number in "Frame" section
4. Check "TCP Segment Len" or expand TCP → Payload to see byte count

---

**7. In part1, identify one packet carrying a client message.**

Answer: Frame 1810

Packet Number: Frame 1810
Source Port: 49224 (client)
Destination Port: 50007 (server)
TCP Segment Length: 25 bytes
Message Content: First client message from in-proj.txt

**Which field contains the application data?**

Answer: The application data is in the "TCP Payload" or "Data" field under the TCP protocol layer. In the packet details, expand "Transmission Control Protocol" and you'll see the payload data at the bottom.

*To find:*
1. Filter: `tcp.port == 50007 && tcp.len > 0`
2. Look for packets going from client → server
3. Expand packet → TCP → Payload/Data section

---

**8. In part1, identify the corresponding echo reply from the server.**

Answer: Frame 1812

Packet Number: Frame 1812
Source Port: 50007 (server)
Destination Port: 49224 (client)
TCP Segment Length: 25 bytes
Reply Content: Processed/transformed version of the client's message (case-swapped and reversed)

*To find:*
1. After finding client message packet, look at the next few packets
2. Find packet going from server → client
3. Check payload for the processed (reversed + case-swapped) message

---

### Part C: Packet Sizes

**9. How many total bytes were sent from client → server, and from server → client?**

**Part 1 (Loopback):**
- Client → Server: 25 bytes (application data)
- Server → Client: 25 bytes (application data)

**Part 2 (Network):**
- Client → Server: [FILL IN] bytes  
- Server → Client: [FILL IN] bytes

*To find in Wireshark:*
1. Statistics → Conversations → TCP tab
2. Find the conversation on port 50007
3. Check "Bytes A→B" (one direction) and "Bytes B→A" (other direction)
4. OR manually sum up TCP.len for all data packets in each direction

---

**10. Which packet in the capture is largest in terms of payload size?**

Answer: Frame 1810 or Frame 1812 (both are 25 bytes)

Packet Number: Frame 1810 (client message) or Frame 1812 (server reply)
Payload Size: 25 bytes
Content: First message from in-proj.txt and its transformed response

Note: In Part 1, the client sent one message of 25 bytes and the server replied with 25 bytes. Both have the same payload size.

*To find:*
1. In Wireshark, add column: Right-click column headers → Column Preferences → Add "TCP Segment Length"
2. Click on the "TCP Segment Len" column header to sort
3. Find the packet with largest value (excluding 0)

---

## 5. Network Analysis Observations

### TCP Three-Way Handshake
[OPTIONAL - Add screenshot or description of SYN, SYN-ACK, ACK packets]

### Differences Between Part 1 and Part 2
**Part 1 (Loopback):**
- Interface: [Loopback adapter]
- IP addresses: Both source and destination are 127.0.0.1
- Faster transmission (no actual network)
- [Other observations]

**Part 2 (Different Machines):**
- Interface: [Network adapter]
- IP addresses: Different IPs (e.g., 192.168.1.100 and 192.168.1.200)
- Actual network transmission
- [Other observations]

---

## 6. Challenges and Solutions

**Challenges Encountered:**
1. [Describe any issues you faced]
2. [e.g., "Initial confusion about case swapping vs reversing order"]

**Solutions:**
1. [How you resolved them]
2. [e.g., "Created test script to verify logic before implementing"]

---

## 7. Conclusions

This project provided hands-on experience with:
- TCP socket programming in Python
- Client-server communication architecture
- Network packet capture and analysis
- Understanding transport-layer protocols
- Analyzing application-layer data in network traffic

Key Learnings:
- [What you learned]
- [Important concepts understood]

---

## Appendix: Instructions to Run

### Prerequisites
- Python 3.x
- Wireshark (for packet capture)

### Running the Programs

**Server:**
```bash
python server.py
```

**Client (in separate terminal):**
```bash
python client.py
```

### Files Submitted
1. `client.py` - Client implementation
2. `server.py` - Server implementation
3. `proj1_part1.pcap` - Loopback capture
4. `proj1_part2.pcap` - Network capture
5. `report.pdf` - This report

---

**End of Report**
