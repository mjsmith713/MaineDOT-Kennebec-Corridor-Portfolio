# Phase 1: Build Folders and Lock CRS
import os
from pathlib import Path

base_dir = Path(r"S:\MaineDOT_Corridor_Portfolio\05_Erosion_Wildlife_Viability")
list_of_subfolders = ["00_Raw_Data", "01_Working_GeoPackage","02_QGIS_Projects","03_Layouts_PDF", "04_Processed_Data", "05_Zip_Archive", "06_Scripts"]
for subfolders in list_of_subfolders:
    os.makedirs(os.path.join(base_dir, subfolders),exist_ok=True)
print("Created Project 05 folders:", os.listdir(base_dir))
