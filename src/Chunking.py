import os
def get_chunks():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, "..", "Data", "Admission.txt")
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()
    raw_chunks = text.split("###")
    chunks = []
    for chunk in raw_chunks:
        chunk = chunk.strip()
        if  (chunk):
            chunks.append(chunk)
    return chunks