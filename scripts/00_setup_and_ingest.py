from pathlib import Path
import geopandas as gpd
import rasterio as rio
from rasterio.warp import calculate_default_transform, reproject, Resampling

BASE_DIR = Path(r"S:/MaineDOT_Corridor_Portfolio")
RAW_DIR = BASE_DIR / "00_Raw_Data"
TARGET_CRS = "EPSG:26919"
BUFFER_METERS = 16093.4

PROJECTS = [
    "01_Route17_202_Bottlenecks",
    "02_Culvert_Bridge_Detours",
    "03_First_Last_Mile_Walkshed",
    "04_EV_Corridor_Equity_Gap",
]

SUBFOLDERS = [
    "01_Working_GeoPackage",
    "02_QGIS_Projects",
    "03_Layouts_PDFs",
]


def build_folders():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for proj in PROJECTS:
        for sub in SUBFOLDERS:
            (BASE_DIR / proj / sub).mkdir(parents=True, exist_ok=True)
    print(f"[OK] Folder tree verified under: {BASE_DIR}")


def build_study_mask(county_shp_name="Maine_County_Boundaries.shp", county_name="Kennebec"):
    county_path = RAW_DIR / county_shp_name
    if not county_path.exists():
        print(f"[SKIP] Place '{county_shp_name}' in {RAW_DIR} to generate clip mask.")
        return None

    counties = gpd.read_file(county_path).to_crs(TARGET_CRS)
    name_col = next(c for c in counties.columns if "NAME" in c.upper() or "COUNTY" in c.upper())
    kennebec = counties[counties[name_col].str.contains(county_name, case=False, na=False)].copy()

    study_mask = kennebec.buffer(BUFFER_METERS).union_all()
    mask_gdf = gpd.GeoDataFrame(
        {"study_area": ["Kennebec_10mi_Buffer"]},
        geometry=[study_mask],
        crs=TARGET_CRS,
    )
    print("[OK] Built Kennebec County + 10-mile study mask in EPSG:26919")
    return mask_gdf


def ingest_vectors(mask_gdf):
    if mask_gdf is None:
        return

    vector_files = list(RAW_DIR.glob("*.shp")) + list(RAW_DIR.glob("*.geojson"))
    if not vector_files:
        print(f"[INFO] No raw .shp or .geojson files found in {RAW_DIR} yet.")
        return

    for shp in vector_files:
        layer_name = shp.stem.lower()
        print(f"Processing vector: {shp.name} -> {layer_name}")

        gdf = gpd.read_file(shp)
        if gdf.crs is None:
            print(f"  [WARN] {shp.name} has no CRS defined; skipping.")
            continue

        gdf = gdf.to_crs(TARGET_CRS)
        gdf["geometry"] = gdf["geometry"].make_valid()
        clipped = gpd.clip(gdf, mask_gdf)

        for proj in PROJECTS:
            gpkg_path = BASE_DIR / proj / "01_Working_GeoPackage" / f"{proj}.gpkg"
            clipped.to_file(gpkg_path, layer=layer_name, driver="GPKG")

    print("[OK] All raw vectors reprojected, repaired, clipped, and loaded into GeoPackages.")


def ingest_rasters():
    raster_files = list(RAW_DIR.glob("*.tif"))
    for tif in raster_files:
        out_tif = BASE_DIR / "00_Raw_Data" / f"{tif.stem}_utm19n.tif"
        with rio.open(tif) as src:
            transform, width, height = calculate_default_transform(
                src.crs, TARGET_CRS, src.width, src.height, *src.bounds
            )
            kwargs = src.meta.copy()
            kwargs.update({"crs": TARGET_CRS, "transform": transform, "width": width, "height": height})

            with rio.open(out_tif, "w", **kwargs) as dst:
                for i in range(1, src.count + 1):
                    reproject(
                        source=rio.band(src, i),
                        destination=rio.band(dst, i),
                        src_transform=src.transform,
                        src_crs=src.crs,
                        dst_transform=transform,
                        dst_crs=TARGET_CRS,
                        resampling=Resampling.bilinear,
                    )
        print(f"[OK] Reprojected raster saved: {out_tif.name}")


if __name__ == "__main__":
    build_folders()
    mask = build_study_mask(county_shp_name="Maine_County_Boundaries.shp", county_name="Kennebec")
    ingest_vectors(mask)
    ingest_rasters()
