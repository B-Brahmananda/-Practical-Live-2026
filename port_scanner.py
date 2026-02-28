"""
Create a dictionary named common_ports that maps port numbers (integers) to their service name (strings).
Example: 22: "SSH", 80: "HTTP", 443: "HTTPS".
Write a Function called check_port(port_number).
Inside the function:
If the port is in the dictionary, return: "Common Port: [Service Name]"
If the port is NOT in the dictionary, return: "Unique/Custom Port"
Test it: Call the function three times with different numbers (e.g., 22, 8080, 443) and print the results.
"""
# 1. Dictionary of common ports
common_ports = {
    21: "FTP",
    22: "SSH",
    80: "HTTP",
    443: "HTTPS",
    3389: "RDP"
}

available_ports = {}
# 2. Define the function
def check_port(port):
    if port in common_ports:
        service = common_ports[port]
        return (f"common port detected {port},{service}")
    else:
        return "Clean Port"# Change this based on your if/else logic

# 3. Test the function
print(check_port(22))   # Should return "Common Port: SSH"
print(check_port(8080)) # Should return "Unique/Custom Port"
print(check_port(443))  # Should return "Common Port: HTTPS"

def all_port():
    for port_num, service_names in common_ports.items():
        print(port_num, service_names)

all_port()