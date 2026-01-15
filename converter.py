import mammoth
from markdownify import markdownify as md
from bs4 import BeautifulSoup
import os
import uuid
import re

def clean_html(html_content):
    """
    Pre-processes HTML to fix common conversion issues.
    Returns:
        str: Flattened and cleaned HTML.
    """
    soup = BeautifulSoup(html_content, 'html.parser')


    for table in soup.find_all('table'):
        rows = table.find_all('tr')
        if not rows:
            continue

        matrix = {} 
        max_col = 0
        

        for r_idx, tr in enumerate(rows):
            c_idx = 0
            while (r_idx, c_idx) in matrix:
                c_idx += 1
                
            for cell in tr.find_all(['td', 'th']):
                while (r_idx, c_idx) in matrix:
                    c_idx += 1
                
                try:
                    rowspan = int(cell.get('rowspan', 1))
                except ValueError:
                    rowspan = 1
                try:
                    colspan = int(cell.get('colspan', 1))
                except ValueError:
                    colspan = 1
                

                if 'rowspan' in cell.attrs: del cell['rowspan']
                if 'colspan' in cell.attrs: del cell['colspan']
                
                matrix[(r_idx, c_idx)] = cell
                

                for r in range(rowspan):
                    for c in range(colspan):
                        if r == 0 and c == 0:
                            continue
                        empty_cell = soup.new_tag(cell.name)
                        empty_cell.string = "" 
                        matrix[(r_idx + r, c_idx + c)] = empty_cell
                
                c_idx += colspan
            
            max_col = max(max_col, c_idx)


        if matrix:
            final_row_idx = max(k[0] for k in matrix.keys()) + 1
        else:
            final_row_idx = 0


        new_tbody = soup.new_tag('tbody')
        for r in range(final_row_idx):
            new_tr = soup.new_tag('tr')
            for c in range(max_col):
                cell_content = matrix.get((r, c))
                if cell_content:
                    new_tr.append(cell_content)
                else:
                    empty = soup.new_tag('td')
                    new_tr.append(empty)
            new_tbody.append(new_tr)
            
        table.clear()
        table.append(new_tbody)



    for cell in soup.find_all(['td', 'th']):
        for p in list(cell.find_all('p')):
            p.unwrap()

        for img in cell.find_all('img'):
            src = img.get('src')
            if src:

                if not src.startswith('./') and not src.startswith('/') and not src.startswith('http'):
                     src = './' + src
                placeholder = f"IMGPLACEHOLDER{src}ENDIMGPLACEHOLDER"
                img.replace_with(placeholder)


    for _ in range(5):
        changes = False
        for li in soup.find_all('li'):
            children = [c for c in li.contents if not (isinstance(c, str) and not c.strip())]
            if len(children) == 1 and children[0].name in ['ul', 'ol']:
                nested_list = children[0]
                li.replace_with(*nested_list.contents)
                changes = True
        if not changes:
            break

    return str(soup)

def convert_docx_to_md(input_path, output_path, image_dir):
    
    if not os.path.exists(image_dir):
        os.makedirs(image_dir)

    def convert_image(image):
        with image.open() as image_bytes:
            encoded_src = image_bytes.read()
            
        extension = image.content_type.split("/")[-1]
        filename = f"{uuid.uuid4()}.{extension}"
        file_path = os.path.join(image_dir, filename)
        
        with open(file_path, "wb") as f:
            f.write(encoded_src)
            
        return {"src": os.path.join(image_dir, filename)}

    with open(input_path, "rb") as docx_file:
        result = mammoth.convert_to_html(docx_file, convert_image=mammoth.images.inline(convert_image))
        html = result.value
        messages = result.messages 
        for message in messages:
            print(f"Mammoth message: {message}")
            
    with open("debug.html", "w", encoding="utf-8") as html_file:
        html_file.write(html)

    cleaned_html = clean_html(html)


    markdown_text = md(cleaned_html, heading_style="ATX", strip=['style']) 
    

    markdown_text = re.sub(r'IMGPLACEHOLDER(.*?)(?:[ \t\n]*)ENDIMGPLACEHOLDER', r'![](\1)', markdown_text, flags=re.DOTALL)

    with open(output_path, "w", encoding="utf-8") as md_file:
        md_file.write(markdown_text)
