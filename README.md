# 🏦 Bank Networking Project

**Computer Networks Case Study — Axis Bank**

> Simulating a 4-floor bank network using **Cisco Packet Tracer**, analysing traffic with **Wireshark**, and implementing a custom client-server application using **Socket Programming**.

**Authors:**
- Pulipati Kushank — `CSE20132`
- Roshan Vasu — `CSE20141`
- Rupak NS — `CSE20142`

**Institution:** Amrita School of Engineering, Bangalore

---

## 📁 Project Structure

```
bank-networking-project/
│
├── cisco-packet-tracer/          # Cisco Packet Tracer simulation files (.pkt)
│   ├── BankNetwork_Main.pkt      # Full 4-floor bank network simulation
│   ├── Hub.pkt                   # Hub-based topology demo
│   ├── RouterToRouter.pkt        # Router-to-router connectivity demo
│   └── Test.pkt                  # Test/verification topology
│
├── socket-programming/           # Python socket programming (client-server)
│   ├── server.py                 # Bank server — receives transactions
│   └── client.py                 # Bank client — sends transactions
│
├── docs/
│   └── ProjectReport.docx        # Full project report (IEEE format)
│
├── presentation/
│   └── BankNetworking_Presentation.pptx   # Project presentation slides
│
└── README.md                     # This file
```

---

## 📌 Abstract

This project focuses on **designing and implementing a bank's network** using Cisco Packet Tracer (CPT). It provides robust communication between various floors of a bank. Users on any floor can access the Internet or LAN through this network. Additional tools — Wireshark (for traffic analysis) and Socket Programming (for custom client-server applications) — are incorporated to enhance functionality and security.

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|------|---------|
| Cisco Packet Tracer | Network simulation and configuration |
| Wireshark | Packet capture and traffic analysis |
| Python (Socket) | Custom client-server bank application |
| Routers | Inter-floor and Internet routing |
| Multilayer Switches | Advanced routing + security per floor |
| Switches | Device-to-device LAN connectivity |
| Serial DTE Cables | Router-to-router connections |
| Copper Crossover Cables | Switch-to-multilayer-switch links |
| Copper Straight-through Cables | Switch-to-PC connections |

---

## 🖧 Network Architecture

The bank network spans **4 floors**, each containing:

```
Internet
   |
[Router] ←── Serial DTE ──→ [Router on other floors]
   |
[Multilayer Switch] ←── Copper Crossover ──→ [Multilayer Switches]
   |
[Switch] ←── Copper Crossover
   |
[PCs / Workstations] ←── Copper Straight-through
```

- **Topology:** Star topology on each floor
- **Line Configuration:** Point-to-Point (P2P)
- **Transmission Mode:** Full-Duplex
- **Switching Method:** Packet Switching
- **Category:** LAN (Local Area Network)
- **Communication Channel:** Cat-5 UTP cable with RJ-45 connectors

---

## 🚀 How to Run the Project

### Part 1 — Cisco Packet Tracer Simulations

**Prerequisites:** [Download Cisco Packet Tracer](https://www.netacad.com/courses/packet-tracer) (free with Cisco NetAcad account)

**Steps:**

1. Open **Cisco Packet Tracer**.
2. Go to `File → Open` and navigate to the `cisco-packet-tracer/` folder.
3. Open the files in this recommended order:

| File | What it demonstrates |
|------|----------------------|
| `Hub.pkt` | Basic hub topology — broadcasts to all devices |
| `RouterToRouter.pkt` | Direct router-to-router connectivity via Serial DTE |
| `Test.pkt` | Test network — ping between floors |
| `BankNetwork_Main.pkt` | Full 4-floor bank network with all devices configured |

4. In `BankNetwork_Main.pkt`:
   - Click **Simulation Mode** (clock icon at bottom-right).
   - Use the **Add Simple PDU** tool (envelope icon) to send packets between PCs on different floors.
   - Watch the packet travel through switches → multilayer switch → router → destination.
   - Switch back to **Realtime Mode** and use the **Command Prompt** on any PC to `ping` another PC.

**Example ping test:**
```
PC0> ping 192.168.2.1
```

---

### Part 2 — Socket Programming (Client-Server)

**Prerequisites:** Python 3.x installed

**Step 1 — Start the Server**

Open a terminal and run:
```bash
cd socket-programming/
python server.py
```

You should see:
```
==================================================
  BANK NETWORK SERVER
==================================================
  Host : your-hostname
  Port : 12345
  Waiting for client connections...
==================================================
```

**Step 2 — Run the Client** (in a second terminal)

```bash
cd socket-programming/
python client.py
```

You should see:
```
==================================================
  BANK NETWORK CLIENT
==================================================
  Connecting to Server: your-hostname:12345
==================================================
[+] Connected to server at your-hostname:12345
[>] Sent to server: Transfer: ACC123 -> ACC456 | Amount: $5000
[<] Received from server: ACK: Transaction 'Transfer: ACC123 -> ACC456 | Amount: $5000' received by Bank Server.
[-] Client socket closed.
```

**Step 3 — Stop the Server**

Press `Ctrl+C` in the server terminal to shut it down gracefully.

---

### Part 3 — Wireshark Traffic Analysis

1. Open **Wireshark**.
2. Select your active network interface (e.g., `Wi-Fi` or `Ethernet`).
3. In the filter bar, type:
   ```
   tcp.port == 12345
   ```
4. Start the server (`python server.py`), then run the client (`python client.py`).
5. Observe the TCP handshake (SYN → SYN-ACK → ACK) and data exchange in Wireshark.

---

## 📡 Network Design Details

### Connecting Devices

- **Switches** — Connect PCs on each floor via MAC address-based forwarding.
- **Multilayer Switches** — Connect floor switches; perform routing + security functions.
- **Routers** — Route packets between floors and to the Internet via IP addresses.

### Security

- User identification codes and passwords at the device level.
- Encryption techniques to protect sensitive financial data in transit.
- Firewall configurations on routers and multilayer switches.
- Wireshark monitoring for detecting unauthorized access attempts and malicious traffic.

---

## 📄 Documentation

- Full project report: [`docs/ProjectReport.docx`](docs/ProjectReport.docx)
- Presentation slides: [`presentation/BankNetworking_Presentation.pptx`](presentation/BankNetworking_Presentation.pptx)

---

## 🧾 References

- Cisco Packet Tracer Documentation — https://www.netacad.com
- Wireshark User Guide — https://www.wireshark.org/docs/
- Python `socket` module — https://docs.python.org/3/library/socket.html
- Forouzan, B.A. — *Data Communications and Networking*, 5th Edition

---

## 📝 License

This project was submitted as an academic case study at **Amrita School of Engineering, Bangalore**. All rights reserved by the authors.
