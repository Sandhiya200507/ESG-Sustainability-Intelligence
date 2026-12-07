import json
import re
from datetime import datetime
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


class ReportGenerationAgent:

    def run(self, input_data):

        company_name = input_data.get(
            "company_name", "Unknown Company"
        )

        report_data = {
            "report_title": "ESG Sustainability Intelligence Report",
            "generated_at": datetime.now().isoformat(),
            "company_name": company_name,
            "esg_results": input_data.get("esg_results", {}),
            "evidence": input_data.get("evidence", []),
            "compliance": input_data.get("compliance", {}),
"verification": input_data.get("verification", {}),
"category_coverage": input_data.get("compliance", {}).get(
    "category_coverage", {}
),
"category_coverage_percentage": input_data.get("compliance", {}).get(
    "category_coverage_percentage", {}
)
        }

        output_dir = Path("reports")
        output_dir.mkdir(exist_ok=True)

        safe_name = re.sub(
            r"[^a-zA-Z0-9_-]+", "_", company_name
        ).strip("_") or "company"

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        json_path = output_dir / f"{safe_name}_esg_report_{timestamp}.json"
        pdf_path = output_dir / f"{safe_name}_esg_report_{timestamp}.pdf"

        with json_path.open("w", encoding="utf-8") as file:
            json.dump(
                report_data,
                file,
                indent=4,
                ensure_ascii=False
            )

        pdf = canvas.Canvas(str(pdf_path), pagesize=A4)

        width, height = A4
        y = height - 50

        def write_line(text):

            nonlocal y

            if y < 60:
                pdf.showPage()
                y = height - 50

            pdf.setFont("Helvetica", 9)
            pdf.drawString(50, y, str(text)[:110])
            y -= 18

        write_line("ESG SUSTAINABILITY INTELLIGENCE REPORT")
        write_line("=" * 55)

        write_line(f"Company: {company_name}")
        write_line(f"Generated: {report_data['generated_at']}")

        write_line("")
        write_line("ESG RESULTS")
        write_line("-" * 40)

        for key, value in report_data["esg_results"].items():
            write_line(f"{key}: {value}")

        write_line("")
        write_line("COMPLIANCE RESULTS")
        write_line("-" * 40)

        for key, value in report_data["compliance"].items():
            write_line(f"{key}: {value}")
            write_line("")
        write_line("ESG CATEGORY COVERAGE")
        write_line("-" * 40)

        for category, count in report_data["category_coverage"].items():
            write_line(f"{category}: {count} detections")

        write_line("")
        write_line("ESG CATEGORY COVERAGE PERCENTAGE")
        write_line("-" * 40)

        for category, percentage in report_data["category_coverage_percentage"].items():
            write_line(f"{category}: {percentage}%")
     
        write_line("")
        write_line("")
        write_line("IMPORTANT NOTE")
        write_line("-" * 40)
        write_line(
            "ESG coverage percentages are based on keyword detection."
        )
        write_line(
            "They do not represent actual ESG performance scores"
        )
        write_line(
            "or regulatory compliance certification."
        )
        write_line("VERIFICATION RESULTS")
        write_line("-" * 40)

        for key, value in report_data["verification"].items():
            write_line(f"{key}: {value}")

        write_line("")
        write_line("SUPPORTING EVIDENCE")
        write_line("-" * 40)

        for index, item in enumerate(report_data["evidence"], start=1):

            if not isinstance(item, dict):
                continue

            write_line(f"Evidence {index}")
            write_line(f"Source: {item.get('source', item.get('url', 'N/A'))}")
            write_line(f"Page: {item.get('page', item.get('page_number', 'N/A'))}")
            write_line(f"Text: {item.get('text', item.get('content', 'N/A'))}")

            write_line("")

        if not report_data["evidence"]:
            write_line("No supporting evidence available.")

        pdf.save()

        return {
            "report": report_data,
            "json_file": str(json_path),
            "pdf_file": str(pdf_path),
            "status": "completed"
        }