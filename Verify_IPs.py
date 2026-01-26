Incoming_IPs = ["192.168.1.1", "10.0.0.5","172.16.0.100","192.168.1.5"]
Blacklist_IPs = ["10.0.0.5", "172.16.0.100"]
flagged_threat_IPs = []

for IPs in Incoming_IPs:
    if IPs in Blacklist_IPs:
        print(f"Identified threat ip {IPs}")
        flagged_threat_IPs.append(IPs)

print(flagged_threat_IPs)
print(f"The number of malicious IPs are {len(flagged_threat_IPs)}")
