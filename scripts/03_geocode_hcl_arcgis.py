import time
from pathlib import Path
import pandas as pd
import geopandas as gpd
import subprocess,sys

subprocess.check_call([sys.executable, "-m", "pip", "install", "geopy"])
from geopy.geocoders import ArcGIS

base_dir = Path(r"S:\MaineDOT_Corridor_Portfolio\06_Crash_Safety_Screening")
in_csv = base_dir / "04_Processed_Data" / "kennebec_hcl_clean.csv"
out_gpkg = base_dir / "01_Working_GeoPackage" / "06_Crash_Safety_Screening.gpkg"

df = pd.read_csv(in_csv)
geolocator = ArcGIS(timeout=10)

lats, lons = [], []
for idx, row in df.iterrows():
    query = f"{row['Clean_Address']}, {row['Town']}, Maine"
    try:
        loc = geolocator.geocode(query)
        if loc:
            lats.append(loc.latitude)
            lons.append(loc.longitude)
            print(f"[Matched {idx+1}/{len(df)}] {query} -> ({loc.latitude:.5f}, {loc.longitude:.5f})")
        else:
            lats.append(None); lons.append(None)
            print(f"[Missed  {idx+1}/{len(df)}] {query}")
    except Exception as e:
        lats.append(None); lons.append(None)
        print(f"[Error   {idx+1}/{len(df)}] {e}")
    time.sleep(0.25)

df["Latitude"] = lats
df["Longitude"] = lons
matched = df.dropna(subset=["Latitude", "Longitude"]).copy()

gdf = gpd.GeoDataFrame(
    matched,
    geometry=gpd.points_from_xy(matched["Longitude"], matched["Latitude"]),
    crs="EPSG:4326"
).to_crs("EPSG:26919")

gdf.to_file(out_gpkg, layer="kennebec_hcl_2023_2025", driver="GPKG")
print(f"\nDone! Saved {len(gdf)} of {len(df)} HCL intersections to {out_gpkg.name} (EPSG:26919)")
