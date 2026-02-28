class scanner :
    def __init__(self,target_ip,scanner_name):
        self.ip = target_ip
        self.name = scanner_name
        self.logs = []

    def start_scan(self):
        print(f"{self.name} ... is scanning, {self.ip}")
        self.logs.append("no vulnerabilities found")

    def show_reports(self):
        print(f"Report for {self.ip} : {self.logs}")

network_scanner = scanner("192.168.1.1", "Alpha-scanner")
cloud_scanner = scanner("10.0.0.5","cloud-watch")

network_scanner.start_scan()
network_scanner.show_reports()