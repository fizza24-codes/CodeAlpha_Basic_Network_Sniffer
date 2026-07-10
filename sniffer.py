import scapy.all as scapy

def packet_callback(packet):
    # Check karna ke packet mein IP layer mojood hai ya nahi
    if packet.haslayer(scapy.IP):
        src_ip = packet[scapy.IP].src  # Kahan se data aa raha hai
        dst_ip = packet[scapy.IP].dst  # Kahan data ja raha hai
        proto = packet[scapy.IP].proto  # Kaunsa protocol use ho raha hai
        
        # Screen par simple words mein display karna
        print(f"[+] Packet: Source IP: {src_ip} --> Destination IP: {dst_ip} | Protocol: {proto}")

print("=== CodeAlpha: Basic Network Sniffer Starting ===")
print("Internet traffic monitor ho rahi hai... (Stop karne ke liye Ctrl+C dabayen)\n")

# Packet capturing shuru karna (Prank/Sniffing)
scapy.sniff(prn=packet_callback, store=False)
