# DOCX to Markdown Converter

A simple and easy-to-use Python tool to convert DOCX documents into clean, formatted Markdown. This tool extracts images, simplifies tables, and produces high-quality Markdown output suitable for documentation sites, blogs, and other Markdown-based platforms.

## Features

*   **High-Quality Conversion**: Uses `mammoth` for reliable DOCX parsing and `markdownify` for flexible Markdown generation.
*   **Image Extraction**: Automatically extracts images from the document and saves them to a local directory.
*   **Table Optimization**: Flattens complex tables (handling `rowspan` and `colspan`) to ensure they render correctly in standard Markdown viewers.
*   **Clean Output**:
    *   Removes unnecessary styles.
    *   Unwraps paragraphs inside table cells for cleaner grids.
    *   Fixes nested list structures.
    *   Handles image paths correctly.

## Requirements

*   Python 3.x
*   dependencies listed in `requirements.txt`

## Installation

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    cd docx_to_md
    ```

2.  Install the required packages:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the script from the command line:

```bash
python main.py <input_file> <output_file> [options]
```

### Arguments

*   `input_file`: Path to the source DOCX file.
*   `output_file`: Path where the generated Markdown file will be saved.
*   `--image-dir`: (Optional) Directory to store extracted images. Defaults to `images`.

### Examples

**Basic conversion:**

```bash
python main.py document.docx output.md
```

**Specify a custom image directory:**

```bash
python main.py usage_guide.docx guide.md --image-dir assets/img
```

## How It Works

1.  **Extraction**: The tool uses `mammoth` to convert the DOCX content into raw HTML and extract embedded images.
2.  **Cleaning**: A custom HTML cleaning process runs to:
    *   Flatten table cell spans (Markdown tables don't support `rowspan`/`colspan`).
    *   unwrap unnecessary paragraph tags within tables.
    *   Fix list nesting issues.
    *   Replace images with temporary placeholders for safe processing.
3.  **Conversion**: `markdownify` converts the cleaned HTML into Markdown.
4.  **Final Polish**: Image placeholders are restored to standard Markdown image syntax pointing to the extracted files.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
