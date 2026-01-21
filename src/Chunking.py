# Step 1: Read the text file
with open("Data/Admission.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Step 2: Split text by heading marker ###
raw_chunks = text.split("###")

# Step 3: Clean and store valid chunks
chunks = []

for chunk in raw_chunks:
    chunk = chunk.strip()

    if chunk:  # ignore empty chunks
        chunks.append(chunk)

# # Step 4: Verify chunks
# print(f"Total chunks created: {len(chunks)}\n")

# for i, chunk in enumerate(chunks, start=1):
#     print(f"---- Chunk {i} ----")
#     print(chunk)
#     print("\n")
def get_chunks():
    return chunks

