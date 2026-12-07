from pathlib import Path
from pypdf import PdfReader


class DocumentExtractionAgent:

    def run(self, input_data):

        uploaded_file = input_data.get("uploaded_file")
        file_path = input_data.get("file_path")

        if uploaded_file is not None:
            if not uploaded_file.name.lower().endswith(".pdf"):
                raise ValueError("Only PDF documents are supported")

            uploaded_file.seek(0)
            reader = PdfReader(uploaded_file)
            file_name = uploaded_file.name

        elif file_path:
            path = Path(file_path)

            if not path.is_file():
                raise FileNotFoundError(f"File not found: {path}")

            if path.suffix.lower() != ".pdf":
                raise ValueError("Only PDF documents are supported")

            reader = PdfReader(str(path))
            file_name = path.name

        else:
            raise ValueError("Please provide a PDF file")

        pages = []

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            pages.append({
                "page_number": page_number,
                "text": text
            })

        return {
            "file_name": file_name,
            "total_pages": len(pages),
            "pages": pages,
            "status": "completed"
        }