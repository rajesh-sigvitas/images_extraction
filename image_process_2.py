import os
import json
import re

parent_directory = '/home/sig/Desktop/pj/extraction_file/Tiff_folder'
output_file = 'jan.json'

def extract_patent_id(folder):
    """
    Extract normalized patent ID:
    - Remove starting 'US'
    - Remove starting 'O'
    - Extract digits
    - Remove leading zeros
    """
    # Step 1: Remove US
    if folder.startswith("US"):
        folder = folder[2:]

    # Step 2: Remove O at start
    if folder.startswith("O"):
        folder = folder[1:]

    # Step 3: Extract the first number sequence
    match = re.search(r'(\d+)', folder)
    if not match:
        return folder

    number_part = match.group(1)

    # Step 4: Remove leading zeroes
    number_part = number_part.lstrip('0')

    return number_part

data = []
processed = 0

for folder in os.listdir(parent_directory):
    folder_path = os.path.join(parent_directory, folder)
    if not os.path.isdir(folder_path):
        continue

    patent_id = extract_patent_id(folder)
    images_list = []

    for filename in os.listdir(folder_path):
        if filename.lower().endswith(('.tif', '.tiff')):
            images_list.append({
                "image_name": filename,
                "image_path": os.path.join(folder_path, filename)
            })

    if images_list:
        data.append({
            "patent_id": patent_id,
            "images": images_list
        })
        processed += 1
        print(f"🆔 Folder: {folder} ➝ Patent ID: {patent_id}")

# Save JSON
with open(output_file, 'w') as f:
    json.dump(data, f, indent=4)

print(f"\n🎯 Completed: {processed} patent image folders processed")
print(f"📄 JSON saved → {output_file}")
