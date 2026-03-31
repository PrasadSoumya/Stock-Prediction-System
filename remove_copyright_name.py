import os
import glob

tpl_dir = os.path.join('app', 'templates')
for filepath in glob.glob(os.path.join(tpl_dir, '*.html')):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content.replace('&copy; <a href="#">Kumar Laxmikant</a>', '&copy; <a href="#">Your Name</a>')
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filepath}")
