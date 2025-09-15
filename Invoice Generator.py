from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from datetime import datetime

def generate_invoice(invoice_number, client_name, client_address, items, total_amount, due_date, filename=r"C:\Users\eggbe\OneDrive\Documents\Java Art\Projects_for_CV\invoice.pdf"):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    #the Header
    c.setFont("Helvetica-Bold", 16)
    c.drawString(30, height - 40, f"INVOICE: #{invoice_number}")
    
    #the client's information
    c.setFont("Helvetica-Bold", 16)
    c.drawString(30, height - 60, f"Client: {client_name}")
    c.drawString(30, height - 80, f"Address: {client_address}")
    c.drawString(30, height - 100, f"Date: #{datetime.today().strftime('%B %d, %Y')}")
    c.drawString(30, height - 120, f"Due Date: #{due_date}")
    
    #the item's table
    c.setFont("Helvetica", 12)
    y_position = height - 200
    for item in items:
        c.drawString(30, y_position, item["description"])
        c.drawString(200, y_position, f"£{item['unit_price']:.2f}")
        c.drawString(300, y_position, str(item["quantity"]))
        c.drawString(400, y_position, f"£{item['amount']:.2f}")
        y_position -= 20
    
    #the Total  
    c.setFont("Helvetica-Bold", 12)
    c.drawString(400, y_position - 20, f"Total: £{total_amount:.2f}")
    
    #to save the PDF
    c.save()
    
invoice_number = "123456"
client_name = "John Savella"
client_address = "12 Portner Grove, Wilkes, San Diego, CA"
items = [
    {"description": "Product 1", "unit_price": 10.00, "quantity":2, "amount": 20.00},
    {"description": "Product 2", "unit_price": 15.00, "quantity":2, "amount": 25.00}
    
]
total_amount = sum(item["amount"] for item in items)
due_date = "November 27, 2024"

generate_invoice(invoice_number, client_name, client_address, items, total_amount, due_date)