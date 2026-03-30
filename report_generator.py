from fpdf import FPDF

def generate_report(data):

    pdf = FPDF()

    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200,10,"Reporte de Seguridad", In=True)

    for host in data:
        pdf.cell(200,10,f"Host: {host['ip']}", In=True)

        for port in host["ports"]:

            pdf.cell(200,10,f"Puerto {port['port']} - {port['service']}", In=True)
        
        pdf.output("Reporte.pdf")