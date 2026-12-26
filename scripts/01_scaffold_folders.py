# Phase 1: Mobilize "&" Set Project Directory Tree Builder
import geopandas as gpd
import os
import rasterio as rio
from pathlib import Path

base_dir = Path(r"S:\MaineDOT_Corridor_Portfolio")

list_of_projects = ["01_Route17_202_Bottlenecks", "02_Culvert_Bridge_Detours", "03_First_Last_Mile_Walkshed","04_EV_Corridor_Equity_Gap"]

subfolders = ["01_Working_GeoPackage", "02_QGIS_Projects", "03_Layouts_PDFs", "04_raw_data", "05_processed_data"]

def build_folders():
    for project in list_of_projects:
        for sub in subfolders:
            target_path = base_dir/project/sub
            target_path.mkdir(parents=True, exist_ok=True)
            print(f"[created] {target_path}")

if __name__=="__main__":
    build_folders()
    print("All project folders are ready!")
