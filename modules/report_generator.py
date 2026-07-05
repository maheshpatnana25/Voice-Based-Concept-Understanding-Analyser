"""
report_generator.py
----------------------
Generates a downloadable PDF report summarizing the evaluation results.
"""

from fpdf import FPDF


class ReportPDF(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 14)
        self.cell(0, 10, "VBCUA - Evaluation Report", ln=True, align="C")
        self.ln(5)


def create_pdf_report(transcript: str, similarity_label: str, score: float,
                       feedback: str, waveform_image_path: str, output_path: str):
    """
    Build a PDF report containing transcript, scores, feedback, and waveform.
    """
    pdf = ReportPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)

    pdf.multi_cell(0, 8, f"Transcript:\n{transcript}\n")
    pdf.multi_cell(0, 8, f"Conceptual Understanding: {similarity_label}")
    pdf.multi_cell(0, 8, f"Final Score: {score}/100\n")
    pdf.multi_cell(0, 8, f"Feedback:\n{feedback}\n")

    if waveform_image_path:
        pdf.image(waveform_image_path, w=170)

    pdf.output(output_path)
    return output_path
