import pytesseract
from pdf2image import convert_from_path
import os

# Ruta del ejecutable de tesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# PDF (ruta completa)
PDF_FILE = r"D:\usuarios\dpnna01\Downloads\ro.pdf"

# Carpeta temporal donde se guardarán las páginas convertidas
TEMP_DIR = "tmp_images"

os.makedirs(TEMP_DIR, exist_ok=True)

print("¿Existe el PDF?:", os.path.exists(PDF_FILE))

# Convertir PDF a imágenes
pages = convert_from_path(
    PDF_FILE,
    dpi=300,
    poppler_path=r"D:\usuarios\dpnna01\Downloads\Release-25.11.0-0\poppler-25.11.0\Library\bin"
)

print(f"Total páginas: {len(pages)}")

output_text = ""

for i, page in enumerate(pages):
    img_path = f"{TEMP_DIR}/page_{i+1}.png"
    page.save(img_path, "PNG")
    print(f"OCR de página {i+1}…")

    text = pytesseract.image_to_string(img_path, lang="spa")
    output_text += f"\n\n--- Página {i+1} ---\n{text}"

# Guardar resultados
with open("resultado_ocr.txt", "w", encoding="utf-8") as f:
    f.write(output_text)

print("OCR listo. Archivo guardado como resultado_ocr.txt")
