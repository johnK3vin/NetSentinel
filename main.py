from ui import show_banner, menu, show_ports, show_host_info, show_vulnerabilities
from network_discovery import discover_network
from scanner import scan_host
from os_detector import detect_os
from device_detector import detect_device
from vuln_scanner import scan_vulnerabilities

show_banner()

while True:

    opcion= menu()

    #ESCANEAR RED
    if opcion == "1":

        network = input("Ingresa La IP: ")
        hosts= discover_network(network)

        for host in hosts:
            print("Escaneando: ", host)
            results= scan_host(host)

            for i in results:
                print(i)
    
    #ENCONTRAR PUERTOS ABIERTOS
    elif opcion == "2":
        ip = input("Ingresa la IP:")

        results = scan_host(ip)

        show_ports(results)

    #ENCONTRAR VULNERABILIDAD
    elif opcion == "3":
        network= input("Ingresa la IP:")
        ports= scan_host(network)

        show_ports(ports)
        risks,cves = scan_vulnerabilities(ports)
        show_vulnerabilities(risks, cves)


    #ESCANEO DE SISTEMA OPERATIVO
    elif opcion == "4":
        network = input("Ingresa la IP: ")
        hosts = discover_network(network)

        for host in hosts:
            ports = scan_host(host)
            os_name= detect_os(host)
            device = detect_device(ports)
            show_host_info(host, os_name, device)

            show_ports(ports)
            

    elif opcion == "0":
        break
