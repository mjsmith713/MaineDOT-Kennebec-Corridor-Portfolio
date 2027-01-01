import geopandas as gpd
from pathlib import Path 

# Phase 1: Set Paths using Pathlib
base_dir =  Path(r"S:\MaineDOT_Corridor_Portfolio\06_Crash_Safety_Screening")
roads_path = next((base_dir/"00_Raw_Data"/"me_public_roads").glob ("*.shp"))
boundary_path = base_dir/"01_Working_GeoPackage"/"study_area.gpkg"
out_path = base_dir/"01_Working_GeoPackage"/"roads_clipped.gpkg"
target_crs = "EPSG:26919"

# Phase 2: Read both vector layers and align to crs EPSG:26919
roads = gpd.read_file(roads_path).to_crs(target_crs)
boundary = gpd.read_file(boundary_path).to_crs(target_crs)

# Phase 3: Clip roads to your study area and save
clipped_roads = gpd.clip(roads,boundary)
clipped_roads.to_file(out_path, driver = "GPKG")

print(f"Done! Clipped {len(clipped_roads)},road segments to: {out_path.name}")



