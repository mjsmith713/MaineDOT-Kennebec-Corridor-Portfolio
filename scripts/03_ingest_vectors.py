from pathlib import Path
import geopandas as gpd

# 1. Configuration & Paths (matching your S: drive folder names)
base_dir = Path(r"S:/MaineDOT_Corridor_Portfolio")
raw_dir = base_dir / "00_raw_data"
mask_gpkg = raw_dir / "kennebec_study_mask.gpkg"
target_crs = "EPSG:26919"

projects = [
    "01_Route17_202_Bottlenecks",
    "02_Culvert_Bridge_Detours",
    "03_First_Last_Mile_Walkshed",
    "04_EV_Corridor_Equity_Gap",
]

# Folders inside 00_raw_data to skip during vector ingestion
skip_folders = {"zips", "zips_archive", "scripts", "me_county_boundary", "me_state_boundary"}

def ingest_vectors():
    # 2. Load the Kennebec County 10-mile study mask created in Script 02
    print(f"[READING MASK] {mask_gpkg}")
    study_mask = gpd.read_file(mask_gpkg, layer="study_mask").to_crs(target_crs)

    # 3. Find all .shp files inside your extracted subfolders
    shp_files = [
        p for p in raw_dir.rglob("*.shp")
        if not any(part.lower() in skip_folders for part in p.parts)
    ]

    if not shp_files:
        print("[WARN] No shapefiles found to process.")
        return

    # 4. Reproject, repair geometry, clip, and write to each project's GeoPackage
    for shp in shp_files:
        layer_name = shp.stem.lower()
        print(f"\n[PROCESSING] {shp.name} -> layer: '{layer_name}'")

        gdf = gpd.read_file(shp)
        if gdf.crs is None:
            print(f"  [SKIP] {shp.name} has no CRS defined.")
            continue

        gdf = gdf.to_crs(target_crs)
        gdf["geometry"] = gdf["geometry"].make_valid()
        clipped = gpd.clip(gdf, study_mask)
        print(f"  [CLIPPED] Kept {len(clipped)} features inside study mask.")

        for project in projects:
            out_gpkg = base_dir / project / "01_Working_GeoPackage" / f"{project}.gpkg"
            clipped.to_file(out_gpkg, layer=layer_name, driver="GPKG")

    print("\n[DONE] All base vector layers loaded into all 4 project GeoPackages!")

if __name__ == "__main__":
    ingest_vectors()
