import nmap

def detect_os(ip):
    scanner = nmap.PortScanner()

    scanner.scan(ip, arguments='-O')
    
    os_name= "DESCONOCIDO"

    if ip in scanner.all_hosts():
        if "osmatch" in scanner[ip]:
            matches = scanner[ip]["osmatch"]

            if matches:
                os_name = matches[0]["name"]
    return os_name