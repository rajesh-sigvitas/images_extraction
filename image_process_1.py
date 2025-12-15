import os
import zipfile
from pathlib import Path

# 1. Change this to the path where you unzipped I2005xxxx.ZIP
BASE_DIR = r"/home/sig/Downloads/Tiff_images"  # e.g. "C:/data/I20050104" or "/home/user/I20050104"

# 2. List the folder names you want to SKIP (omit)
FOLDERS_TO_SKIP = {
    "DESIGN",
    "REISSUE",
    "DTDS",
    "PLANT",
}

# 3. Where to put all extracted TIFFs
OUTPUT_DIR = r"/home/sig/Desktop/pj/extraction_file/Tiff_folder"

# ---- No changes needed below this line ---- #

def is_tiff(filename: str) -> bool:
    """Check if a filename looks like a TIFF."""
    return filename.lower().endswith((".tif", ".tiff"))

def extract_all_tiffs():
    base_path = Path(BASE_DIR)
    out_path = Path(OUTPUT_DIR)
    out_path.mkdir(parents=True, exist_ok=True)

    # Loop over ALL immediate subfolders in BASE_DIR
    for folder_path in base_path.iterdir():
        if not folder_path.is_dir():
            continue

        folder_name = folder_path.name

        # Skip folders in the skip list
        if folder_name in FOLDERS_TO_SKIP:
            print(f"Skipping folder (in skip list): {folder_path}")
            continue

        print(f"Processing folder: {folder_path}")

        # Walk inside each folder and find ZIP files
        for root, dirs, files in os.walk(folder_path):
            for fname in files:
                if not fname.lower().endswith(".zip"):
                    continue

                zip_path = Path(root) / fname
                print(f"  Found ZIP: {zip_path}")

                try:
                    with zipfile.ZipFile(zip_path, "r") as z:
                        # Extract into a subfolder named after the ZIP (without extension)
                        zip_stem = zip_path.stem  # e.g. "US1234567"
                        zip_out_dir = out_path / zip_stem
                        zip_out_dir.mkdir(parents=True, exist_ok=True)

                        for member in z.namelist():
                            if is_tiff(member):
                                # Extract only TIFF files
                                print(f"    Extracting TIFF: {member}")
                                inner_name = os.path.basename(member)
                                target_path = zip_out_dir / inner_name

                                with z.open(member) as src, open(target_path, "wb") as dst:
                                    dst.write(src.read())

                except zipfile.BadZipFile:
                    print(f"  ERROR: {zip_path} is not a valid ZIP file, skipping.")

if __name__ == "__main__":
    extract_all_tiffs()
    print("Done.")