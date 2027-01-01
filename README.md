MaineDOT Kennebec County Corridor & Safety GIS Portfolio

Author: Micah Josche Smith, P.E., MSPM, Lean Six Sigma Green Belt
Target Role: Transportation / Highway Program Engineering — Maine Department of Transportation (MaineDOT)
Coordinate Reference System: NAD83 / UTM Zone 19N (EPSG:26919)
Software & Stack: QGIS 3.44 LTR, Python 3 (GeoPandas, Rasterio, Pandas, GeoPy), ArcGIS REST Services, SQL/QGIS Expressions

Executive Overview

This six-project spatial engineering portfolio evaluates corridor capacity, rural culvert detour resilience, multimodal walkability, alternative fuel infrastructure, environmental/terrain viability, and intersection crash safety across Kennebec County, Maine (including targeted corridor screening across Augusta, Manchester, Winthrop, and Readfield). Every workflow adheres to reproducible directory architecture (00_Raw_Data through 06_Scripts), standardized EPSG:26919 planar projection, and 300 dpi ANSI B (17" × 11") cartographic reporting paired with documented technical write-ups.

Portfolio Project Index (Projects 01–06)


#	Project Directory	Engineering Focus & Methodology	Key Quantitative Findings	Deliverables
01
	01_Corridor_Bottleneck_Screening	Peak-hour Volume-to-Capacity (V/C) proxy (K = 10%), AADT to FAADT conversion, and retrograde arterial screening	Evaluated 775 roadway segments across US Route 202 and ME Route 17; isolated peak-hour capacity bottlenecks and retrograde flow segments	Print Layout PDF, Technical Write-Up, Python ETL
02
	02_Culvert_Detour_Resilience	Shortest-path network routing (QNEAT3) simulating rural culvert closures and emergency detour mileage/time impacts	Quantified excess detour distance and travel-time penalties across rural Kennebec stream crossings to prioritize redundant links	Print Layout PDF, Technical Write-Up, Network Scripts
03
	03_First_Last_Mile_Walkshed	5-minute and 10-minute pedestrian network walksheds vs. Euclidean buffers across civic, municipal, and school destinations	Evaluated 13 civic/school hubs; demonstrated how network barriers overstate access under straight-line buffers	Print Layout PDF, Technical Write-Up, Walkshed Analysis
04
	04_Alt_Fuel_Corridor_Equity	NEVI corridor drive-sheds and charging station redundancy screening across regional highway gateways	Mapped EV charging coverage gaps and rural equity access along I-95, US 202, and ME 17 corridors	Print Layout PDF, Technical Write-Up, Drive-Shed Scripts
05
	05_Erosion_Wildlife_Viability	Multi-criteria terrain screening combining NRCS SSURGO soil erodibility (K-Factor), DEM slope (%), and Maine IF&W wildlife habitat	Screened 73 ME011 soil units across 640 km²; flagged 185 Severe/High Erosion-Habitat Conflict zones (4,289.4 acres) intersecting Brook Trout & Deer Wintering areas	05_Erosion_Wildlife_Viability.pdf, WriteUp.pdf, 06_clip_lidar_dem.py, 07_build_ssurgo_kfactor.py
06
	06_Crash_Safety_Screening	Countywide High Crash Location (HCL, 2023–2025) geocoding, Equivalent Property Damage Only (EPDO) weighting, and HSIP countermeasure screening	Geocoded 57 of 57 Kennebec HCL intersections (1,263 total crashes, 368 injury crashes, 1,999 EPDO points); isolated 2 Tier 1 Critical (EPDO ≥ 150) and 4 Tier 2 High-Priority (EPDO 60–149) hotspots	06_Crash_Safety_Screening.pdf, WriteUp.pdf, 01_clipped_roads.py, 02_clean_hcl_addresses.py, 03_geocode_hcl_arcgis.py

ANSI B (431.8 mm × 279.4 mm) Engineering Layout Coordinate TableExport to Sheets

Standardized Project Architecture

Each project directory follows an identical engineering data-management structure:
Show Code
Download diagram SVG

Authoritative Data Sources

• Transportation & Safety: MaineDOT Public Roads Network, MaineDOT AADT Traffic Counts, MaineDOT Public Crash Query Tool (2023–2025 High Crash Locations, CRF ≥ 1.00), Maine Stream Smart / Road-Stream Crossings
• Terrain & Soils: NASA/USGS 30m Digital Elevation Model (DEM), USDA NRCS Soil Survey Geographic Database (SSURGO ME011 — Kennebec County)
• Environmental & Habitat: Maine Department of Inland Fisheries & Wildlife (IF&W) Beginning with Habitat, Deer Wintering Areas, Wild Brook Trout Habitat, and Maine Conserved Lands
