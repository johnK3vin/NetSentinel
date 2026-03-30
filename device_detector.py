def detect_device(ports):
    
    service = [p["service"] for p in ports]

    if "rtsp" in service:
        return "Camara IP"
    if "upnp" in service:
        return "Dispositivo IoT"
    if "domain" in service:
        return "Router / DNS"
    if "http" in service and "ssh" in service:
        return "Servidor Linux" 
    
    return "Dispositivo desconocido"