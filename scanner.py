
import nmap


def scan_host(ip):

    scanner = nmap.PortScanner( )
    scanner.scan(ip, arguments='-sV')

    results = []

    if ip not in scanner.all_hosts():
        print(f"⚠ No se pudo escanear {ip}")
        return results

    for proto in scanner[ip].all_protocols():

        ports = scanner[ip][proto].keys()

        for port in ports:

            service = scanner[ip][proto][port]['name']
            version = scanner[ip][proto][port]['version']

            results.append({
                "port": port,
                "service": service,
                "version": version
            })
    return results
