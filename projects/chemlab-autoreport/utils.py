import matplotlib.pyplot as plt
from fpdf import FPDF
import os

def generate_report(data):
    if not os.path.exists("reports"):
        os.makedirs("reports")
    data.describe().to_csv("reports/summary.csv")
    data.hist()
    plt.savefig("reports/plot.png")
    plt.close()
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(40, 10, "ChemLab AutoReport")
    pdf.output("reports/report.pdf")
