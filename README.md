# MAC Changer

A Python-based MAC Address Changer built for Linux systems. This tool allows security professionals, penetration testers, and students to modify the MAC address of a network interface directly from the command line.

## Overview

The MAC (Media Access Control) address is a unique identifier assigned to every network interface. This project automates the process of changing and verifying MAC addresses using Python, regular expressions, and Linux networking commands.

The tool:

- Displays the current MAC address.
- Changes the MAC address to a user-specified value.
- Verifies whether the change was successful.
- Provides a simple command-line interface.

## Features

- Command-line arguments support.
- MAC address extraction using Regular Expressions.
- Automatic verification after modification.
- Simple and lightweight Python implementation.
- Educational project for learning networking and Python automation.

## Technologies Used

- Python 3
- subprocess
- optparse
- regular expressions (re)
- Linux networking commands (ifconfig)

## Usage

```bash
sudo python3 mac_changer.py -i eth0 -m 00:11:22:33:44:55
```

### Parameters

| Argument | Description |
|-----------|-------------|
| -i | Network Interface |
| -m | New MAC Address |

### Example

```bash
sudo python3 mac_changer.py -i eth0 -m 00:0c:29:21:1b:9f
```

### Sample Output

```text
Current Mac = 08:00:27:12:34:56
[+] Changing Mac Address for eth0 to 00:0c:29:21:1b:9f
[+] Mac Address was Successfully Changed to 00:0c:29:21:1b:9f
```

## Why Is MAC Address Changing Useful?

Changing a MAC address can be useful in authorized security testing and network analysis scenarios:

- Privacy testing and reducing device fingerprinting on local networks.
- Testing MAC-based access controls and network policies.
- Simulating different network devices during lab environments.
- Evaluating how security controls react to device identity changes.
- Understanding Layer 2 networking concepts and network authentication mechanisms. :contentReference[oaicite:0]{index=0}

## Educational Value

This project demonstrates:

- Python automation for system administration.
- Interaction with operating system commands.
- Command-line argument parsing.
- Pattern matching using Regular Expressions.
- Basic networking concepts.
- Verification and error handling techniques.

## Pentesting Relevance

For penetration testers and security students, understanding MAC address manipulation helps in:

- Learning how network identification works.
- Testing environments that rely on MAC-based controls.
- Building custom security automation tools.
- Understanding how tools such as macchanger operate internally. :contentReference[oaicite:1]{index=1}

## Future Improvements

- Replace deprecated `ifconfig` with `ip link`.
- Generate random MAC addresses automatically.
- Restore original MAC address.
- Add logging support.
- Improve error handling.
- Support vendor-based MAC generation.

## Disclaimer

This project is intended for educational purposes and authorized security testing only. Always obtain proper authorization before performing any security assessment on networks or systems you do not own or manage.
