Engineering & GIS Learning Log — December 25–26, 2026

Project Focus: MaineDOT Kennebec County Corridor & Multimodal Screening Portfolio (Projects 01–04)
Target Role: Assistant Transportation Engineer (ATE) — MaineDOT Highway Program (24 Child Street, Augusta, ME)
Software & Standards: QGIS 3.44.15 LTR · Python (GeoPandas) · NAD83 / UTM Zone 19N (EPSG:26919) · AASHTO / MUTCD / PROWAG / NEVI

1. Key Milestones Completed

• Portfolio Deadline Met Early: Completed all four core Kennebec County transportation engineering studies (Projects 01–04) ahead of schedule, including ANSI B (11" × 17") and A4 Print Layout PDFs, a reusable QGIS Print Layout template (.qpt), clickable Technical Write-Up PDFs, and tailored Highway Program Panel Questions PDFs.
• Project 01 (01_Route17_202_Bottlenecks): Isolated 775 roadway segments along ME Route 17 (0017X) and US Route 202 (0202X), computed peak-hour Volume-to-Capacity ratios (vc_proxy = round(("faadt" * 0.10) / "capacity", 2)), and confirmed spatial overlap with MaineDOT Retrograde Arterials at Manchester / Western Avenue (V/C up to 1.12), the Lewiston–Winthrop–Augusta US 202 spine, and the eastern ME 17 / ME 32 approach.
• Project 03 (03_First_Last_Mile_Walkshed): Digitized 13 civic, school, and downtown hubs across Augusta, Hallowell, Manchester, Winthrop, and Readfield; populated WGS84 latitude and longitude via EPSG:26919 -> EPSG:4326 coordinate transforms; contrasted 0.25-mi (5-min) and 0.50-mi (10-min) Euclidean rings against Service Area street walksheds (15 m snap tolerance); and ran Join Attributes by Location (Summary) to classify 1 Hub Type vs. 2+ Hub Types walkable cores.
• Project 04 (04_EV_Corridor_Equity_Gap): Audited 7 public EV charging hubs (36 total stalls) using live OpenStreetMap metadata (24 DC Fast stalls 150–250 kW at I-95 Exit 112; 12 municipal Level 2 stalls 7 kW), modeled 5-minute (5,364 m / 3.33 mi) and 10-minute (10,729 m / 6.67 mi) network drive-sheds at 40 mph, and ran Join Attributes by Location (Summary) on 2.5-mi / 5.0-mi multi-ring buffers to quantify Augusta redundancy versus Winthrop's single-station risk and the northwestern rural EV charging desert (Readfield, Mount Vernon, Belgrade).

2. Technical Concepts & QGIS Workflows Reinforced

• Traffic Engineering (K = 10% vs. Density): Distinguished the Design Hourly Volume factor (K = 0.10)—which converts 24-hour FAADT into single peak-hour volume for division against hourly capacity—from physical traffic density (pc/mi/ln) used to assign Level of Service (LOS A–F).
• Network Analysis & Spatial Joins: Applied Multi-Ring Buffer (Constant Distance), Service Area (from Layer) with 15.0 m topology tolerance, and Join Attributes by Location (Summary) (count and unique predicates) to expose river and highway severance barriers (Kennebec River, US 202, ME 17, ME 41).
• Cartographic Standardization: Built a reusable ANSI B (431.8 × 279.4 mm) Print Layout template (.qpt) with locked map frames, aligned bottom callout cards, categorized symbology merges, and standardized metadata blocks.
• MaineDOT Highway Program Alignment: Connected GIS corridor screening to real-world at-grade capital solutions (adaptive signal coordination, dedicated turn lanes, access management, roundabouts, PROWAG ADA curb ramps ≤ 8.33%, and winter bridge-deck lifecycle discipline).

3. Next Steps (Starting Monday, Dec 28, 2026)

1. Upload Projects 01–04 PDFs, Python QA scripts (04_qa_check_layers.py), .qpt template, and README.md to GitHub (MaineDOT-Kennebec-Corridor-Portfolio).
2. Kick off Project 05 (05_Erosion_Wildlife_Viability) in QGIS 3.44.15 LTR using Maine LiDAR DEM slope, NRCS SSURGO soil erodibility, multi-year land cover change, and Maine IF&W Beginning with Habitat wildlife corridors.