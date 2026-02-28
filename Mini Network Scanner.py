"""
Scenario:
You have a list of IP addresses that just connected to your server. You want to generate a report showing which IPs are using "Dangerous" ports.
Requirements:
The Data:
A list of IPs: ["192.168.1.1", "10.0.0.5", "172.16.0.100"]
A dictionary of dangerous ports: {21: "FTP", 22: "SSH", 445: "SMB"}
The Function:
Create a function scan_network(ip_list, port_dict).
The Logic:
Inside the function, create an empty list called findings.
Use a nested loop (a loop inside a loop):
For every IP in the ip_list...
Check every Port in the port_dict...
Create a string: "Flagged: [IP] is using [Service]" and append it to findings.
The Output:
Return the findings list.
Outside the function, print the final list.
Why this is real-world:
In AI, this is "Feature Engineering"—taking raw data and creating specific alerts. In Cybersecurity, this is "Vulnerability Mapping."Docstring for Level_1.Mini Network Scanner
"""

def scan_network(ip_list, port_dict):
    findings = []  # This will hold our final report strings
    
    # --- START NESTED LOOP ---
    # For each IP...
        # For each Port/Service in the dictionary...
            # Create a string: f"Flagged: {ip} is using {service}"
            # Add that string to the findings list
    # --- END NESTED LOOP ---
    
    return findings

# --- TEST DATA ---
target_ips = ["192.168.1.1", "10.0.0.5", "172.16.0.100"]
dangerous_ports = {21: "FTP", 22: "SSH", 445: "SMB"}

# --- EXECUTION ---
report = scan_network(target_ips, dangerous_ports)

# Print the report line by line
for entry in report:
    print(entry)
