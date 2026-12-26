MaineDOT Kennebec County Corridor & Multimodal Screening Portfolio

Author: Micah Josche Smith, P.E. (MSPM, BBA, Lean Six Sigma Green Belt)
Location: Readfield, Maine
Tools & Standards: QGIS 3.44.15 LTR · Python (GeoPandas) · NAD83 / UTM Zone 19N (EPSG:26919) · AASHTO / MUTCD / PROWAG / NEVI

Portfolio Overview

This repository contains four applied transportation engineering and GIS screening studies analyzing highway capacity, culvert detour resilience, pedestrian walksheds, and electric vehicle charging equity across Kennebec County, Maine (Augusta, Hallowell, Manchester, Winthrop, and Readfield). Every spatial layer was standardized to NAD83 / UTM Zone 19N (EPSG:26919) and verified via automated Python geometry and attribute QA/QC checks (04_qa_check_layers.py) prior to cartographic production.

Featured Engineering Studies


1. ME Route 17 & US Route 202 Capital Corridor Bottleneck Screening

• Directory: 01_Route17_202_Bottlenecks/
• Scope: Screened 775 roadway segments along ME Route 17 (0017X) and US Route 202 (0202X) using MaineDOT Forecasted Annual Average Daily Traffic (FAADT) converted to Design Hourly Volume (K = 10%) against baseline hourly capacity, overlaid with official MaineDOT Retrograde Arterials and Priority Mobility Corridors.
• Key Findings: Identified severe peak-hour congestion clustering at the Manchester / Western Avenue convergence (V/C proxy up to 1.12), the Lewiston–Winthrop–Augusta US 202 commuter spine (0.53–0.95), and the eastern ME 17 / ME 32 Jefferson–Whitefield funnel (0.53–0.88), contrasting sharply with free-flowing rural feeder legs (0.02–0.35).
• Deliverables: Project_01_Route17_202_Bottlenecks.pdf · MaineDOT_Project_01_Bottlenecks_Writeup.pdf

2. Rural Culvert Vulnerability & Detour Resilience Screening (Readfield & Western Kennebec)

• Directory: 02_Culvert_Bridge_Detours/
• Scope: Evaluated MaineDOT Large Culverts across Readfield and western Kennebec County (ME 17, ME 41, ME 135) using shortest-path network detour modeling (Service Area / Shortest Path) to quantify added mileage and travel-time penalties (@ 40 mph) during hydraulic washouts or full-depth replacements.
• Key Findings: Pinpointed critical single-point-of-failure crossings where arterial closures force multi-mile rural detours onto lower-capacity town roads, informing staged construction, temporary bypasses, and Stream Smart / AOP hydraulic upsizing.
• Deliverables: Project_02_Culvert_Bridge_Detours.pdf · MaineDOT_Project_02_Culvert_Bridge_Detours_Writeup.pdf

3. First/Last-Mile Walkshed & Destination Diversity Screening (Complete Streets & SRTS)

• Directory: 03_First_Last_Mile_Walkshed/
• Scope: Contrasted 5-minute (0.25 mi / 402.3 m) and 10-minute (0.50 mi / 804.7 m) Euclidean buffers against street-network Service Area walksheds (15 m snap tolerance) across 13 digitized civic, school, and downtown hubs in Augusta, Hallowell, Manchester, Winthrop, and Readfield, followed by a spatial intersection summary (Join Attributes by Location) measuring destination diversity (unique(hub_type)).
• Key Findings: Quantified multi-category walkable cores (2+ hub types) in downtown Augusta, Winthrop, and Readfield Corner while exposing physical pedestrian severance caused by the Kennebec River (Augusta/Hallowell), high-speed US 202 / ME 41 / ME 133 crossings (Winthrop/Manchester), and ME 17 shoulder gaps between Readfield Corner and Maranacook Area Schools.
• Deliverables: Project_03_First_Last_Mile_Walkshed.pdf (ANSI B 11"×17" 3-Panel Layout) · MaineDOT_Project_03_Technical_Writeup.pdf

4. Alternative Fuel Corridor (NEVI) & Rural EV Equity Gap Screening

• Directory: 04_EV_Corridor_Equity_Gap/
• Scope: Audited 7 public EV charging hubs (36 total stalls) across central Kennebec County (24 DC Fast stalls 150–250 kW at I-95 Exit 112; 12 municipal Level 2 stalls 7 kW), modeling 5-minute (3.33 mi) and 10-minute (6.67 mi) network drive-sheds (@ 40 mph) alongside 2.5-mile and 5.0-mile multi-ring redundancy buffers (Join Attributes by Location).
• Key Findings: Demonstrated 100% concentration of DC Fast charging along I-95 Exit 112, single-station diversion risk in Winthrop (1 Level 2 hub / 2 stalls), and a complete Rural EV Charging Desert across Readfield, Mount Vernon, Belgrade, and northern Manchester outside the 10-minute drive-shed.
• Deliverables: Project_04_EV_Corridor_Equity_Gap.pdf (ANSI B 11"×17" Layout) · MaineDOT_Project_04_Technical_Writeup.pdf

Repository Structure

Show Code
Download diagram SVG

Data Sources & Quality Assurance

• Primary Data: MaineDOT Public Roads, Large Culverts, Retrograde Arterials, and Priority Mobility Corridors (MaineDOT GeoLibrary); OpenStreetMap (OSM) / National Renewable Energy Laboratory (AFDC) EV station attributes.
• QA/QC Protocol: Automated Python verification (GeoPandas) enforcing EPSG:26919 projection consistency, null-geometry checks, and bounding-box validation prior to QGIS Print Layout export.