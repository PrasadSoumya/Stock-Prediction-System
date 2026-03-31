import os
import glob

tpl_dir = os.path.join('app', 'templates')
for filepath in glob.glob(os.path.join(tpl_dir, '*.html')):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace the "Designed By..." string
    new_content = content.replace('Designed By <a href="https://portfolio-website-azure-eta.vercel.app/">Kumar Laxmikant</a>', '')
    
    # Also if they wanted the copyright name replaced too, but they only asked for designed by 
    # I will be cautious and just remove "Designed By ..."

    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filepath}")
