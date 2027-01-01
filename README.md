# Hack The Box — Dancing

![platform](https://img.shields.io/badge/platform-HackTheBox-9FEF00)
![OS](https://img.shields.io/badge/OS-Windows-00A4EF)
![difficulty](https://img.shields.io/badge/difficulty-Very%20Easy-2ECC71)

> **Target:** 10.129.143.232 &nbsp; **OS:** Windows &nbsp; **Difficulty:** Very Easy &nbsp; **Attack path:** guest/null SMB session → read `WorkShares\James.P\flag.txt`

## Summary

Dancing is a Windows host exposing SMB (port 445). The server allows a **guest / null session**, and a non-default share called **WorkShares** is readable without credentials. That share contains per-user folders; `James.P\flag.txt` is world-readable and holds the flag.

## 1. Reconnaissance

### Nmap

![nmap](images/t1_nmap.png)

| Port | Service |
|------|---------|
| 135/tcp | MSRPC |
| 139/tcp | NetBIOS-SSN |
| 445/tcp | SMB (microsoft-ds) |
| 5985/47001 | WinRM / WSMan |

A standard Windows port set. SMB signing is *enabled but not required*, and the box is a Starting Point SMB lesson, so the share service on 445 is the target.

## 2. SMB — guest access to WorkShares

SMB permits an anonymous/guest session here. Listing shares reveals the non-default **WorkShares**, and we can browse it and read files without authentication. (`smbclient` is the usual tool — `smbclient -N -L //10.129.143.232/` — here a short Python `smbprotocol` guest session does the same on a minimal Kali.)

![smb](images/t2_smb.png)

The share holds two user folders; `James.P\flag.txt` is readable and contains the flag. The Python helper used is included in [`recon/dancing_smb.py`](recon/dancing_smb.py).

## Flag

| Flag | Value |
|------|-------|
| flag | `5f61c10dffbc77a704d76016a22f1664` |

## Task answers

| # | Question | Answer |
|---|----------|--------|
| 1 | What does the 3-letter acronym SMB stand for? | Server Message Block |
| 2 | What port does SMB use to operate at? | 445 |
| 3 | What network communication model does SMB use, architecturally speaking? | client-server |
| 4 | What is the service name for port 445 that came up in our Nmap scan? | microsoft-ds |
| 5 | What is the "flag" or "switch" we can use with the SMB tool to "list" the contents of the share? | -L |
| 6 | How many shares are there on Dancing? | 4 |
| 7 | What is the name of the share we are able to access in the end as guest? | WorkShares |
| 8 | What is the command we can use within the SMB shell to download the files we find? | get |

## Remediation

- **Disable guest/anonymous SMB access** (`RestrictAnonymous`, disable the Guest account, require authentication).
- **Require SMB signing** to prevent tampering/relay.
- **Remove sensitive files from open shares** and apply least-privilege NTFS/share ACLs.
- **Segment and firewall SMB** (445/139) so it is never reachable from untrusted networks.

---

*For authorized Hack The Box lab use / educational purposes only.*
