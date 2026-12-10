"""Run in the project root. Appends map cells only; original cells and outputs are retained."""
import json
from pathlib import Path
import shutil
import tempfile
import uuid

ROOT = Path(__file__).resolve().parent
MARK = "geographic-maps-addon-v1"

def md(s):
    return {"cell_type":"markdown","id":uuid.uuid4().hex[:8],"metadata":{},"source":s.strip().splitlines(keepends=True)}
def code(s):
    return {"cell_type":"code","id":uuid.uuid4().hex[:8],"metadata":{},"source":s.strip().splitlines(keepends=True),"execution_count":None,"outputs":[]}

common = '''using CSV, DataFrames, Plots
include(joinpath("src", "geographic_maps.jl"))
map_polygons, map_labels, map_study = load_map_data()
map_output = joinpath("results", "maps")
mkpath(map_output)'''

notes = r'''## Supplementary geographical visualizations

<!-- geographic-maps-addon-v1 -->

The preceding calculations are unchanged. These maps use actual county outlines from the NOAA-derived UScounties dataset distributed with Basemap (boundary vintage not verified). The data values are joined by county identifier. The surrounding counties are shown only for context; the study still contains the original 13 counties. The map geometry is used for visualization only and does not replace the distances, coordinates or assumptions used in the optimization. See `data/raw/county_map_source.txt` for provenance.'''

cells1 = [md(notes),code(common + '''
map_regional = CSV.read(joinpath("data", "processed", "regional_data.csv"), DataFrame)
map_candidates = CSV.read(joinpath("data", "processed", "candidate_assessment.csv"), DataFrame)'''),
md(r'''### Biomass availability and estimated demand

Each county is colored according to its annual total, using five equal-width intervals. The supply map uses $B_i/1000$ (thousand dry metric tons per year) and the demand map uses $D_k/10^6$ (million liters per year). Colors represent county totals, not measured density within the county. The data are taken directly from the processed inputs.'''),
code('''p_biomass_map = county_heatmap(map_polygons, map_study,
    map_regional.county_id, map_regional.available_biomass_tons ./ 1000,
    "Available biomass by county (2023)", "kt/year")
display(p_biomass_map)
savefig(p_biomass_map, joinpath(map_output,"biomass_availability_map.png"))

p_demand_map = county_heatmap(map_polygons, map_study,
    map_regional.county_id, map_regional.ethanol_demand_liters ./ 1e6,
    "Estimated E20 demand by county (2023)", "ML/year")
display(p_demand_map)
savefig(p_demand_map, joinpath(map_output,"ethanol_demand_map.png"))'''),
md(r'''### Candidate suitability

The color shows the logistics-based score $SI_r$ calculated in Section 10. The scale is fixed from 0 to 1. A high score indicates a stronger relative ranking under our assumptions; it does not establish actual land suitability or construction eligibility.'''),
code('''p_suitability_map = county_heatmap(map_polygons, map_study,
    map_candidates.county_id, map_candidates.suitability_score,
    "Candidate suitability by county", "score"; limits=(0.0,1.0))
display(p_suitability_map)
savefig(p_suitability_map,joinpath(map_output,"candidate_suitability_map.png"))'''),
md(r'''### Illustrative continuous demand heatmap

To visualize a smooth spatial pattern, we use inverse-distance weighting of the county demand totals at representative label points inside the county polygons:

$$\widehat D(s)=\frac{\sum_i D_i/d(s,s_i)^2}{\sum_i1/d(s,s_i)^2}.$$

Here $s$ is a grid point and $s_i$ is a representative point of county $i$. The distance is approximated from longitude and latitude differences with a cosine correction. A small positive floor avoids division by zero. Values are displayed only inside the study area. This is an interpolation of county totals, not a local demand density, actual station locations or a prediction of consumption at any individual point. It is for presentation only and is not used by the MILP.'''),
code('''p_smooth_demand = smooth_county_map(map_polygons,map_study,
    map_regional.county_id,map_regional.ethanol_demand_liters ./ 1e6,
    "Illustrative demand pattern (interpolated county totals)","ML/year")
display(p_smooth_demand)
savefig(p_smooth_demand,joinpath(map_output,"ethanol_demand_smooth_map.png"))''')]

cells2 = [md(notes),code(common + '''
map_supply = CSV.read(joinpath("results","baseline","supply_results.csv"),DataFrame)
map_facilities = CSV.read(joinpath("results","baseline","facility_results.csv"),DataFrame)'''),
md(r'''### Optimized biomass utilization

The map uses the resource utilization calculated from the baseline solution:

$$U_i=100\frac{\sum_r X_{ir}}{B_i}.$$

A county with a higher percentage contributes a larger fraction of its available biomass. The map is based on the exported solution, not on theoretical availability. The scale is fixed at 0–100%.'''),
code('''p_utilization_map = county_heatmap(map_polygons,map_study,
    map_supply.county_id,map_supply.utilization_pct,
    "Baseline biomass utilization by county","%";limits=(0.0,100.0))
display(p_utilization_map)
savefig(p_utilization_map,joinpath(map_output,"optimized_biomass_utilization_map.png"))'''),
md(r'''### Selected capacity by county

The map shows the modeled installed capacity $C_r=\sum_q CAP_qY_{rq}$ in million liters per year. A zero value indicates that no refinery is selected in the baseline mathematical solution. This is a county-level model result, not an actual facility location.'''),
code('''p_capacity_map = county_heatmap(map_polygons,map_study,
    map_facilities.county_id,map_facilities.installed_capacity_liters ./ 1e6,
    "Baseline installed capacity by county","ML/year";limits=(0.0,200.0),
    colors=[:whitesmoke,:lightblue,:skyblue,:steelblue,:navy])
display(p_capacity_map)
savefig(p_capacity_map,joinpath(map_output,"optimized_capacity_map.png"))''')]

pairs = [(ROOT / "01_Data_Preparation.ipynb", cells1),(ROOT / "02_Optimization_Model.ipynb",cells2)]
for path,_ in pairs:
    if not path.is_file(): raise SystemExit(f"Missing {path.name}. Extract the update into your project root first.")
backup = Path(tempfile.mkdtemp(prefix="bioethanol_notebook_backup_"))
for path, new_cells in pairs:
    notebook = json.loads(path.read_text(encoding="utf-8"))
    if any(MARK in "".join(c.get("source", "")) for c in notebook["cells"]):
        print(f"{path.name}: already updated; skipped.")
        continue
    shutil.copy2(path,backup/path.name)
    # Existing cells, outputs, execution counts and metadata remain intact.
    notebook["cells"].extend(new_cells)
    if notebook.get("nbformat_minor",0)<5:
        for c in new_cells: c.pop("id",None)
    path.write_text(json.dumps(notebook,ensure_ascii=False,indent=1)+"\n",encoding="utf-8")
    print(f"{path.name}: appended {len(new_cells)} cells.")
print(f"Backups of changed notebooks: {backup}")
