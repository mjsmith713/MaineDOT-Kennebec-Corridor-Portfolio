from pathlib import Path
import geopandas as gpd

# 1. Configuration
base_dir = Path(r"S:/MaineDOT_Corridor_Portfolio")
expected_crs = "EPSG:26919"

projects = [
    "01_Route17_202_Bottlenecks",
    "02_Culvert_Bridge_Detours",
    "03_First_Last_Mile_Walkshed",
    "04_EV_Corridor_Equity_Gap",
]

def run_qa_audit():
    print("=" * 72)
    print("MAINEDOT CORRIDOR PORTFOLIO — GEOPACKAGE QA/QC VALIDATION REPORT")
    print("=" * 72)

    for project in projects:
        gpkg_path = base_dir / project / "01_Working_GeoPackage" / f"{project}.gpkg"
        print(f"\n[PROJECT] {project}")

        if not gpkg_path.exists():
            print(f"  [FAIL] Missing GeoPackage: {gpkg_path}")
            continue

        layers_df = gpd.list_layers(gpkg_path)
        for _, row in layers_df.iterrows():
            layer_name = row["name"]
            gdf = gpd.read_file(gpkg_path, layer=layer_name)

            crs_code = gdf.crs.to_string() if gdf.crs else "NONE"
            empty_count = gdf.geometry.is_empty.sum() + gdf.geometry.isna().sum()
            status = "PASS" if (crs_code == expected_crs and len(gdf) > 0 and empty_count == 0) else "WARN"

            print(
                f"  [{status}] {layer_name:<28} | Features: {len(gdf):<6} "
                f"| Geom: {row['geometry_type']:<15} | CRS: {crs_code} | Empty: {empty_count}"
            )

    print("\n" + "=" * 72)
    print("QA/QC AUDIT COMPLETE")
    print("=" * 72)

if __name__ == "__main__":
    run_qa_audit()
