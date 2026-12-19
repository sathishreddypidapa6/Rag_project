from pathlib import Path

def test_documents_exist():

    project_root = Path(__file__).resolve().parents[1]

    pdf_folder = project_root / "data" / "pdf_flies"
    txt_folder = project_root / "data" / "text_files"

    pdf_files = list(pdf_folder.glob("*.pdf"))
    txt_files = list(txt_folder.glob("*.txt"))

    assert len(pdf_files) > 0, "No PDF files found"
    assert len(txt_files) > 0, "No TXT files found"
