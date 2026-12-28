from pathlib import Path
import pandas as pd

# 1. Point to your extracted SSURGO tabular folder (auto-finds tabular/ inside 00_Raw_Data)
base_dir = Path(r"S:\MaineDOT_Corridor_Portfolio\05_Erosion_Wildlife_Viability")
tabular_dir = next((base_dir / "00_Raw_Data").rglob("tabular"))

# 2. Read raw pipe-delimited SSURGO files (selecting exact column indices by NRCS schema)
# comp.txt: col 1=compname, col 107=mukey, col 108=cokey (0-indexed: 1, 107, 108; col 0=comppct_r)
comp = pd.read_csv(
    tabular_dir / "comp.txt", sep="|", header=None, usecols=[0, 1, 78, 107, 108],
    names=["comppct_r", "compname", "hydgrp", "mukey", "cokey"], dtype={"mukey": str, "cokey": str}
)

# chorizon.txt: col 6=hzdept_r, col 66=kwfact, col 67=kffact, col 169=cokey (0-indexed)
raw_ch = pd.read_csv(tabular_dir / "chorizon.txt", sep="|", header=None, dtype={169: str})
k_cols = [c for c in raw_ch.columns if c not in [6, 169] and pd.to_numeric(raw_ch[c], errors="coerce").dropna().between(0.05, 0.65).mean() > 0.7]
print("Auto-detected K-factor columns:", k_cols)
chorizon = raw_ch[[6, 111, 112, 169]].copy()
chorizon.columns = ["hzdept_r", "kwfact", "kffact", "cokey"]


# Use first mineral topsoil horizon (hzdept_r <= 15 cm) where K-factor is populated
top_horizon = chorizon[chorizon["hzdept_r"] <= 15].copy()
top_horizon["kwfact"] = pd.to_numeric(top_horizon["kwfact"], errors="coerce")
top_horizon["kffact"] = pd.to_numeric(top_horizon["kffact"], errors="coerce")
top_horizon = top_horizon.dropna(subset=["kwfact", "kffact"], how="all").sort_values("hzdept_r").drop_duplicates("cokey")

merged = comp.merge(top_horizon[["cokey", "kwfact", "kffact"]], on="cokey", how="left")
dominant = merged.sort_values("comppct_r", ascending=False).drop_duplicates("mukey").copy()

# 4. Classify MaineDOT Soil Erodibility Risk Tiers
def classify_erodibility(k):
    if pd.isna(k):
        return "Water / Urban / Non-Soil"
    elif k < 0.20:
        return "Low Erodibility (< 0.20)"
    elif k <= 0.36:
        return "Moderate Erodibility (0.20 - 0.36)"
    else:
        return "High Erodibility (> 0.36)"

dominant["erodibility_tier"] = dominant["kwfact"].apply(classify_erodibility)

# 5. Export clean CSV ready for QGIS MUKEY Join
out_csv = base_dir / "04_Processed_Data" / "me011_kfactor.csv"
dominant[["mukey", "compname", "comppct_r", "hydgrp", "kwfact", "kffact", "erodibility_tier"]].to_csv(out_csv, index=False)
print(f"Saved {len(dominant)} Kennebec soil map units to: {out_csv}")
print(dominant["erodibility_tier"].value_counts())
