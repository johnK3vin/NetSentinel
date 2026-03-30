from vulnerability_checker import analyze, search_cve

def scan_vulnerabilities(ports):
    host_risks = []
    host_cves = []

    for p in ports:

        port = p["port"]
        service = p["service"]
 
        risks = analyze(port, service)

        if risks:
            host_risks.extend(risks)

        cves= search_cve(service)

        if cves:
            host_cves.extend(cves)
    
    return list(dict.fromkeys(host_risks)), list(dict.fromkeys(host_cves))