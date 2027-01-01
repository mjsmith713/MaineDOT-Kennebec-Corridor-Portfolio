import re
from pathlib import Path
import pandas as pd

base_dir = Path(r"S:\MaineDOT_Corridor_Portfolio\06_Crash_Safety_Screening")
in_csv = base_dir / "00_Raw_Data" / "kennebec_hcl_intersections_2023_2025.csv"
out_csv = base_dir / "04_Processed_Data" / "kennebec_hcl_clean.csv"

df = pd.read_csv(in_csv)

def clean_intersection(text):
    s = str(text).strip()
    s = re.sub(r"^Int\s+of\s+", "", s, flags=re.IGNORECASE)
    # Insert '&' after common street suffixes when followed by a second street name
    s = re.sub(r"\b(ST|AVE|AV|RD|DR|LN|WAY|BLVD|CIR|CT|PL|TER|PKWY|HWY)\b\s+(?=[A-Z0-9])", r"\1 & ", s, count=1, flags=re.IGNORECASE)
    return s

df["Clean_Address"] = df["Location_Description"].apply(clean_intersection)
df["State"] = "Maine"
df.to_csv(out_csv, index=False)

print(f"Saved {len(df)} cleaned intersections to: {out_csv.name}")
print(df[["Town", "Clean_Address"]].head(8))
