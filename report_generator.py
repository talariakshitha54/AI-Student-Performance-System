from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import Table
from reportlab.lib.pagesizes import letter

def generate_report(name, study, attendance, marks, assignments, result):

    file_name = f"{name}_performance_report.pdf"
    doc = SimpleDocTemplate(file_name, pagesize=letter)

    elements = []
    styles = getSampleStyleSheet()

    # Title
    elements.append(Paragraph("<b>Student Performance Report</b>", styles["Title"]))
    elements.append(Spacer(1, 0.5 * inch))

    # Student Info Table
    data = [
        ["Student Name", name],
        ["Study Hours", study],
        ["Attendance (%)", attendance],
        ["Previous Marks", marks],
        ["Assignments Completed", assignments],
        ["Final Prediction", result]
    ]

    table = Table(data, colWidths=[200, 200])
    elements.append(table)
    elements.append(Spacer(1, 0.5 * inch))

    # Suggestions
    elements.append(Paragraph("<b>Recommendations:</b>", styles["Heading2"]))
    elements.append(Spacer(1, 0.2 * inch))

    if study < 4:
        elements.append(Paragraph("- Increase study hours", styles["Normal"]))
    if attendance < 75:
        elements.append(Paragraph("- Improve attendance", styles["Normal"]))
    if assignments < 5:
        elements.append(Paragraph("- Complete more assignments", styles["Normal"]))

    doc.build(elements)

    return file_name