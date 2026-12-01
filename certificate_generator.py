
import os
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor


def generate_certificate(student_name, skill, score, certificate_code):

    folder = "static/certificates"
    os.makedirs(folder, exist_ok=True)

    filename = f"{certificate_code}.pdf"
    filepath = os.path.join(folder, filename)

    page = landscape(A4)
    pdf = canvas.Canvas(filepath, pagesize=page)

    width, height = page

    # Background
    pdf.setFillColor(HexColor("#f8fafc"))
    pdf.rect(0, 0, width, height, fill=1, stroke=0)

    # Border
    pdf.setStrokeColor(HexColor("#2563eb"))
    pdf.setLineWidth(5)
    pdf.rect(25, 25, width - 50, height - 50)

    # Heading
    pdf.setFillColor(HexColor("#1e3a8a"))
    pdf.setFont("Helvetica-Bold", 30)
    pdf.drawCentredString(
        width / 2, height - 100,
        "CERTIFICATE OF ACHIEVEMENT"
    )

    pdf.setFillColor(HexColor("#333333"))
    pdf.setFont("Helvetica", 17)
    pdf.drawCentredString(
        width / 2, height - 155,
        "AI Career Mentor"
    )

    pdf.drawCentredString(
        width / 2, height - 210,
        "This certificate is proudly presented to"
    )

    # Student name
    pdf.setFillColor(HexColor("#2563eb"))
    pdf.setFont("Helvetica-Bold", 27)
    pdf.drawCentredString(
        width / 2, height - 260,
        str(student_name)
    )

    pdf.setFillColor(HexColor("#333333"))
    pdf.setFont("Helvetica", 16)
    pdf.drawCentredString(
        width / 2, height - 310,
        f"For successfully passing the {skill} Skill Assessment"
    )

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawCentredString(
        width / 2, height - 355,
        f"Score: {score}%"
    )

    pdf.setFont("Helvetica", 11)
    pdf.drawCentredString(
        width / 2, 85,
        f"Certificate ID: {certificate_code}"
    )

    pdf.drawCentredString(
        width / 2, 60,
        "AI Career Mentor - Skill Certification"
    )

    pdf.save()

    return filepath
