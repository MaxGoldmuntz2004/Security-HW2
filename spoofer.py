#!/usr/bin/env python3
from scapy.all import IP, UDP, Raw, send
import sys

def send_packet(src_ip, dst_ip, dst_port, payload):
    # normalize payload to bytes
    if isinstance(payload, str):
        payload = payload.encode('utf-8')
    if not isinstance(payload, (bytes, bytearray)):
        raise TypeError("payload must be str or bytes")

    if len(payload) > 150:
        print("Payload too large (>{} bytes).".format(150))
        return False

    pkt = IP(src=src_ip, dst=dst_ip) / UDP(dport=int(dst_port)) / Raw(load=payload)
    try:
        send(pkt, verbose=False)
        print(f"Sent {len(payload)} bytes: {src_ip} -> {dst_ip}:{dst_port}")
        return True
    except PermissionError:
        print("Permission denied. Try running with sudo.")
        return False
    except Exception as e:
        print("Send error:", e)
        return False

if __name__ == "__main__":
    if len(sys.argv) < 5:
        print("Usage: sudo python3 spoofer.py <src_ip> <dst_ip> <dst_port> <payload>")
        sys.exit(1)
    ok = send_packet(sys.argv[1], sys.argv[2], sys.argv[3], " ".join(sys.argv[4:]))
    sys.exit(0 if ok else 2)
