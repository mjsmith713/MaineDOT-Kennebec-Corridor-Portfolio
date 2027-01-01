import geopandas as geopandas
import os
from pathlib import Path

base_dir = Path(r"S:\MaineDOT_Corridor_Portfolio")
raw_dir = base_dir/"06_Crash_Safety_Screening"
target_crs = "EPSG:26919"

projects = ["06_Crash_Safety_Screening"]
subfolders = ["00_Raw_Data",
              "01_Working_GeoPackage",
              "02_QGIS_Project",
              "03_Layouts_PDF",
              "04_Processed_Data",
              "05_Zip_Archive",
              "06_Scripts"
              ]

def build_folders():
    for project in projects:
        for sub in subfolders:
            target_path = base_dir/project/sub
            target_path.mkdir(parents=True, exist_ok=True)
            print(f"[Created]{target_path}")

if __name__ == "__main__":
    build_folders()
    print("All project folders are ready!")
    






