import os

BASE_DIR = os.path.join(os.path.dirname(__file__), "..", "static")

def get_static_file(path):
    if path == "/":
        path = "/index.html"

    file_path = os.path.join(BASE_DIR, path.lstrip("/"))

    print("DEBUG FILE PATH:", file_path)  # IMPORTANT DEBUG

    if not os.path.exists(file_path):
        return None, "text/plain"

    if file_path.endswith(".html"):
        content_type = "text/html"
    elif file_path.endswith(".css"):
        content_type = "text/css"
    else:
        content_type = "text/plain"

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    return content, content_type