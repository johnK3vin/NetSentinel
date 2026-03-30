import nmap

def discover_network(network):

    scanner = nmap.PortScanner()

    print("Escaneando red....")           
    scanner.scan(hosts=network, arguments='-sn')
    
    ip = scanner.all_hosts()
    hosts = []

  
    for host in scanner.all_hosts():
            hosts.append(host)

    return hosts
