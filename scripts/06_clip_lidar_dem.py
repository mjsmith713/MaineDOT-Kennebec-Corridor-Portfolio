import os
import rasterio as rio
import geopandas as gpd
from pathlib import Path
from rasterio.mask import mask

# Phase 1: Set Paths Using Path()
base_dir = Path(r"S:\MaineDOT_Corridor_Portfolio\05_Erosion_Wildlife_Viability")
dem_path = base_dir/"00_Raw_Data"/"SRTMGL1_44.26N-44.43N_70.05W-69.62W.tif"
boundary_path = base_dir/"01_Working_GeoPackage"/"study_area.gpkg"

out_path = base_dir/"04_Processed_Data"/"1m_dem_clipped.tif"

# Phase 2: Read the Vector Clip Boundary w/Geopandas & Match CRS to Digital Elevation Map (DEM)
boundary = gpd.read_file(boundary_path)
with rio.open(dem_path) as src:
    boundary = boundary.to_crs(src.crs)

# Phase 3: Clip the Raster Using the Polygon Geometry (Crop=True Trims Outside Pixels)


# Phase 4: Copy Metadata & Update Width, Height, and Transform for the Clipped output
with rio.open(dem_path) as src:
    boundary = boundary.to_crs(src.crs)
    clipped_img, clipped_transform = mask(src, boundary.geometry, crop=True)
    out_meta = src.meta.copy()
    out_meta.update({
        "driver": "GTiff",
        "height": clipped_img.shape[1],
        "width": clipped_img.shape[2],
        "transform": clipped_transform,
        "compress": "LZW"
    })

# Phase 5: Save the Clipped 1-meter DEM GeoTIFF
with rio.open(out_path,"w",**out_meta) as dest:
    dest.write(clipped_img)
    print("Successfully clipped LiDAR DEM to:", out_path)
