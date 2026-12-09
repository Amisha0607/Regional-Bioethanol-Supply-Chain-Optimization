SOUTHERN MINNESOTA | Multi-year raw inputs | 2019–2025 where retrieved

Seven model input CSVs preserve original schemas and county IDs. Two additional CSVs record coverage and audit. Extract contents directly into data/raw/. The base year is selected in the notebook, not in the CSV files.

Scope: all previously collected values and additional recent observations retrieved in this update, NOT an exhaustive archive of all agency historical records. 2023 is the only year with all 13 county inputs and statewide inputs complete. 2024 corn production retrieved for six counties only. Some years and counties are absent; never interpret missing records as zero. Use data_coverage.csv before changing years. 2021 corn records for seven counties are inherited from the earlier unverified package; do not use for modeling until checked. Six conflicting 2021 corn observations were corrected using the NASS-derived mirror; see data_audit.csv. 2022/2023 corn observations retained. State fuel 2019–2024 retained from earlier package; 2023 was verified, other years need source rechecking before use. No computed biomass/demand/distances are included.

Additional corn source: ProductOfAmerica/usda-county-yields, public mirror of USDA NASS Quick Stats bulk data, canonical corn grain PRODUCTION in BU, county-level survey. https://github.com/ProductOfAmerica/usda-county-yields . Exact retrieved leaf links recorded in data_audit.csv. USDA official query: https://quickstats.nass.usda.gov/ . NASS reinstated 2024 row crop county estimates in 2025: https://data.nass.usda.gov/Newsroom/Notices/2025/03-19-2025.php . For 2024 full coverage, query SURVEY, CROPS, FIELD CROPS, CORN, CORN, GRAIN - PRODUCTION, MEASURED IN BU, COUNTY, MINNESOTA, 2024, all production practices, annual. Do not fill withheld values with fabricated observations.
Additional population values from FRED series table data (links below), state MNPOP, 2019–2025 where retrieved. Historical FRED estimates may be revised. 2023 and 2024 county population carried from previous packages.

Prior 2023 source notes (applies to 2023 subset only):
SOUTHERN MINNESOTA | 2023 raw-input extracts

All time-dependent regional inputs are for 2023. These are selected and cleaned source-value extracts, not original agency files. Population values are estimates for July 1, 2023, converted from thousands of persons to persons; Census vintage 2025 as disseminated through FRED in March 2026. County IDs C01-C13 are project-assigned. The selected counties are not an official regional definition.

Sources:
Corn production: USDA NASS, 2023 Corn County Estimates, February 23, 2024, page 3. All 13 2023 values checked against source table. https://data.nass.usda.gov/Statistics_by_State/Minnesota/Publications/County_Estimates/2024/MN-CtyEst-Corn-02-24.pdf
State transportation motor gasoline: EIA SEDS Table F10, 2023 transportation column, thousand barrels. https://www.eia.gov/state/seds/sep_fuel/html/fuel_mg.html
State population: US Census Bureau via FRED, MNPOP, 2023 observation. https://fred.stlouisfed.org/data/MNPOP
County population: US Census Bureau via FRED, annual resident population estimates. County series below:
Blue Earth: https://fred.stlouisfed.org/series/MNBLUE5POP
Brown: https://fred.stlouisfed.org/series/MNBROW5POP
Freeborn: https://fred.stlouisfed.org/series/MNFREE7POP
Le Sueur: https://fred.stlouisfed.org/series/MNLESU9POP
Nicollet: https://fred.stlouisfed.org/series/MNNICO3POP
Rice: https://fred.stlouisfed.org/series/MNRICE1POP
Steele: https://fred.stlouisfed.org/series/MNSTEE7POP
Waseca: https://fred.stlouisfed.org/series/MNWASE1POP
Watonwan: https://fred.stlouisfed.org/series/MNWATO5POP
Olmsted: https://fred.stlouisfed.org/series/MNOLMS9POP
Cottonwood: https://fred.stlouisfed.org/series/MNCOTT3POP
Jackson: https://fred.stlouisfed.org/series/MNJACK3POP
Redwood: https://fred.stlouisfed.org/series/MNREDW7POP

County geographic bounds: retained from previous raw package, MnGeo https://mn.gov/mngeo/gis-data-and-maps/more-gis-data-and-maps/coordinates.jsp . Static geographical proxies; not independently rechecked this turn, not guaranteed to be specifically 2023 vintage and not refinery coordinates.
Economic/technical/environmental coefficients: unchanged from previous raw package, Wang et al. (2024) supporting information Table S1. https://doi.org/10.1016/j.jenvman.2023.119883 . Literature assumptions, not 2023 Minnesota measurements.

No biomass supply, county ethanol demand, distances, suitability scores or scenario distributions have been calculated here. County demand requires a documented proxy, E20 is hypothetical, and EIA motor gasoline series includes blended ethanol (confirm definition when estimating demand). A one-year case study supports deterministic optimization and sensitivity analysis, not empirical probability estimation. Preserve original historical files separately if desired.
