import re

with open("requirements.txt", "r", encoding="utf-16le") as f:
    text = f.read()

lines = text.split("\n")
newlines = []
for line in lines:
    line = line.strip()
    if line:
        pkg = re.split(r"==|>=|<=", line)[0].strip()
        newlines.append(pkg)

with open("req_loose.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(newlines))
