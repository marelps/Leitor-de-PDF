#!/usr/bin/env python3
"""
split_pdf.py — Separador de páginas de PDF

Estrutura de pastas esperada:

    Leitor de PDF/
    ├── split_pdf.py        ← este script
    ├── PDF lidos/          ← coloque o PDF original aqui
    └── PDF gerados/        ← os arquivos separados serão salvos aqui

Como executar:
    python split_pdf.py
"""

from pathlib import Path
from pypdf import PdfReader, PdfWriter
import sys


# ── Caminhos relativos ao script ──────────────────────────────────────────────
BASE_DIR    = Path(__file__).parent
INPUT_DIR   = BASE_DIR / "PDF lidos"
OUTPUT_DIR  = BASE_DIR / "PDF gerados"


def encontrar_pdf(pasta: Path) -> Path:
    """Retorna o primeiro PDF encontrado na pasta informada."""
    pdfs = list(pasta.glob("*.pdf"))
    if not pdfs:
        print(f"\n[ERRO] Nenhum arquivo PDF encontrado em: {pasta}")
        print("       Coloque o PDF na pasta 'PDF lidos' e tente novamente.\n")
        sys.exit(1)
    if len(pdfs) > 1:
        print(f"\n[AVISO] Mais de um PDF encontrado em '{pasta}'.")
        print(f"        O programa usará o primeiro: {pdfs[0].name}\n")
    return pdfs[0]


def split_pdf(input_path: Path, output_path: Path) -> None:
    """Separa cada página do PDF em arquivos individuais."""

    # Garante que a pasta de saída existe
    output_path.mkdir(parents=True, exist_ok=True)

    # Lê o PDF de entrada
    try:
        reader = PdfReader(str(input_path))
    except Exception as e:
        print(f"\n[ERRO] Não foi possível abrir o PDF: {e}\n")
        sys.exit(1)

    total_pages = len(reader.pages)

    if total_pages == 0:
        print("\n[AVISO] O PDF não contém nenhuma página.\n")
        sys.exit(0)

    # Calcula o número de dígitos para o zero à esquerda (ex: 01, 02... ou 001, 002...)
    digits = len(str(total_pages)) if total_pages >= 10 else 2

    print(f"\n📄 Arquivo:          {input_path.name}")
    print(f"📦 Total de páginas: {total_pages}")
    print(f"📁 Salvando em:      {output_path}\n")

    for i, page in enumerate(reader.pages):
        page_number = i + 1
        numero_formatado = str(page_number).zfill(digits)
        output_file = output_path / f"resultado_{numero_formatado}.pdf"

        writer = PdfWriter()
        writer.add_page(page)

        # Preserva os metadados do PDF original
        if reader.metadata:
            writer.add_metadata(reader.metadata)

        try:
            with open(output_file, "wb") as f:
                writer.write(f)
            print(f"  ✅ Página {page_number:>{digits}}/{total_pages} → {output_file.name}")
        except Exception as e:
            print(f"  ❌ Erro ao salvar página {page_number}: {e}")

    print(f"\n🎉 Concluído! {total_pages} arquivo(s) salvo(s) em: {output_path}\n")


def main():
    pdf_entrada = encontrar_pdf(INPUT_DIR)
    split_pdf(pdf_entrada, OUTPUT_DIR)


if __name__ == "__main__":
    main()
