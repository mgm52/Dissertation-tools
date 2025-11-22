#!/usr/bin/env python3
"""
PDF to Markdown Converter
Converts a PDF file to a text-only markdown file.
"""

import sys
import pdfplumber
from pathlib import Path


def pdf_to_markdown(pdf_path, output_path=None):
    """
    Convert PDF to markdown format.

    Args:
        pdf_path: Path to input PDF file
        output_path: Path to output markdown file (optional)
    """
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        print(f"Error: PDF file not found: {pdf_path}")
        sys.exit(1)

    if output_path is None:
        output_path = pdf_path.with_suffix('.md')
    else:
        output_path = Path(output_path)

    print(f"Converting {pdf_path} to {output_path}...")

    markdown_content = []

    try:
        with pdfplumber.open(pdf_path) as pdf:
            total_pages = len(pdf.pages)
            print(f"Processing {total_pages} pages...")

            for i, page in enumerate(pdf.pages, 1):
                if i % 10 == 0:
                    print(f"  Processed {i}/{total_pages} pages...")

                # Extract text from page
                text = page.extract_text()

                if text:
                    # Add page separator
                    if i > 1:
                        markdown_content.append("\n\n---\n\n")

                    # Add page number as comment
                    markdown_content.append(f"<!-- Page {i} -->\n\n")

                    # Add the text content
                    markdown_content.append(text)

        # Write to markdown file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(''.join(markdown_content))

        print(f"\nConversion complete!")
        print(f"Output saved to: {output_path}")
        print(f"File size: {output_path.stat().st_size:,} bytes")

    except Exception as e:
        print(f"Error during conversion: {e}")
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 pdf_to_markdown.py <pdf_file> [output_file]")
        print("\nExample:")
        print("  python3 pdf_to_markdown.py dist-sys-notes.pdf")
        print("  python3 pdf_to_markdown.py dist-sys-notes.pdf output.md")
        sys.exit(1)

    pdf_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    pdf_to_markdown(pdf_file, output_file)
