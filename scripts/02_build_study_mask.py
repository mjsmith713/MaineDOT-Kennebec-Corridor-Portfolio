from pathlib import Path
import geopandas as gpd
from shapely.ops import polygonize

# Phase 1: Configuration & Target CRS
base_dir = Path(r"S:\MaineDOT_Corridor_Portfolio")
raw_dir = base_dir/"00_raw_data"
target_crs = "EPSG:26919" # NAD83/UTM Zone 19N (meters)
buffer_meters = 16093.4 # 10 miles in meters

def build_study_mask():
    # Phase 2: Locate your County Boundary Line shapefile inside 00_raw_data subfolders
    lines_path = next(raw_dir.rglob("*County_Boundary_Lines*.shp"))
    print(f"[reading] {lines_path}")
    county_lines = gpd.read_file(lines_path).to_crs(target_crs)

    # Phase 3: Stitch close county border lines into solid polygons
    polygons = list(polygonize(county_lines.union_all()))
    counties_gdf = gpd.GeoDataFrame(geometry=polygons, crs=target_crs)
    print(f"[info] polygonized {len(counties_gdf)} county polygons.")

    # Phase 4: Select Kennebec County using Augusta's UTM 19N Coordinate (438000 E, 4906000 N)
    augusta_pt = gpd.points_from_xy([438000], [4906000], crs=target_crs)[0]
    kennebec = counties_gdf[counties_gdf.contains(augusta_pt)].copy()

    # Phase 5: Buffer by 10 miles and save as a reusable GeoPackage mask
    mask_geom = kennebec.buffer(buffer_meters).union_all()
    mask_gdf = gpd.GeoDataFrame({"study_area": ["kennebec_10mi_buffer"]}, geometry=[mask_geom],crs=target_crs)

    out_gpkg = raw_dir/"kennebec_study_mask.gpkg"
    mask_gdf.to_file(out_gpkg, layer="study_mask", driver="gpkg")
    print(f"[saved] Study mask created at: {out_gpkg}")

if __name__=="__main__":
    build_study_mask()










