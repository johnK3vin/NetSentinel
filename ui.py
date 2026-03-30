from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


#PANEL DE SISTEMA OPERATIVO
def show_host_info(host, os_name, device):
    panel = Panel(
        f"[cyan]Host:[/cyan] {host}\n"
        f"[green]Sistema:[/green] {os_name}\n"
        f"[yellow]Tipo de dispositivo:[/yellow] {device}\n",
        title = "Informacion del host",
        border_style= "blue"
    )
    console.print(panel)

#PANEL INICIO DE PROGRAMA
def show_banner():
    console.print("\n[bold cyan]NetSentinel Security Scanner[/bold cyan]")
    console.print("[green]Escaner de red y vulnerabilidades[/green]\n")

#PANEL DE MENU 
def menu():
    console.print("[bold yellow]Selecciona una opcion[/bold yellow]")

    console.print("1 - Descubrir red")
    console.print("2 - Escanear Host")
    console.print("3 - Buscar Vulnerabilidades")
    console.print("4 - Buscar sistema operativo")
    console.print("5 - Generar reporte")
    console.print("0 - Salir")

    opcion = input("\nOpcion: ")

    return opcion

#PANEL DE TABLAS DE RESULTADOS 
def show_ports(results):

    table = Table(title = "Puertos Detectados")

    table.add_column("Puerto", style="cyan")
    table.add_column("Service", style="green")
    table.add_column("Version", style="magenta")

    for r in results:
        table.add_row(str(r["port"]), r["service"], r["version"])
    
    console.print(table)

#Panel de vulnerabilidades

def show_vulnerabilities(risk, cves):

    if risk:
        console.print("\n[bold red]Riesgos detectados[/bold red]")

        for r in risk:
            console.print(f"⚠ {r}")
    
    if cves:
        table = Table(title="CVE encontrado")

        table.add_column("CVE")

        for c in cves:
            table.add_row(c)

        console.print(table)