import nmap

def check_ports(url):
    print("[*] Checking Open Ports...")
    nm = nmap.PortScanner()
    target = url.replace("http://", "").replace("https://", "").split("/")[0]

    nm.scan(target, '1-100')
    open_ports = []

    for host in nm.all_hosts():
        for proto in nm[host].all_protocols():
            for port in nm[host][proto].keys():
                if nm[host][proto][port]['state'] == 'open':
                    open_ports.append(port)

    return open_ports if open_ports else "No Open Ports Found"
