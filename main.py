import argparse
import sys
import os
from converter import convert_docx_to_md

def main():
    parser = argparse.ArgumentParser(description="Convert DOCX to Markdown.")
    parser.add_argument("input_file", help="Path to the input DOCX file")
    parser.add_argument("output_file", help="Path to the output Markdown file")
    parser.add_argument("--image-dir", help="Directory to store extracted images", default="images")

    args = parser.parse_args()

    if not os.path.exists(args.input_file):
        print(f"Error: Input file '{args.input_file}' not found.")
        sys.exit(1)

    try:
        convert_docx_to_md(args.input_file, args.output_file, args.image_dir)
        print(f"Successfully converted '{args.input_file}' to '{args.output_file}'")
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
