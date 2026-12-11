import json, os, shutil, tempfile
from pathlib import Path

NOTEBOOKS = [
    '01_Data_Preparation.ipynb',
    '02_Optimization_Model.ipynb',
    '03_Model_Validation.ipynb',
    '04_Computational_Analysis.ipynb',
    '05_Model_Extension.ipynb',
]


def md_cell(text):
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": text.splitlines(keepends=True),
    }


def has_marker(nb, marker):
    for c in nb.get('cells', []):
        if c.get('cell_type') == 'markdown' and any(marker in s for s in c.get('source', [])):
            return True
    return False


def insert_after_intro(nb, new_cells):
    cells = nb['cells']
    insert_idx = 1 if cells else 0
    for i, c in enumerate(cells):
        if c.get('cell_type') == 'markdown':
            insert_idx = i + 1
            break
    nb['cells'] = cells[:insert_idx] + new_cells + cells[insert_idx:]

# --- notebook-specific content ---
NB1 = [
md_cell(r'''<!-- EXPLANATORY-DIAGRAMS-NB1 -->
## How to Read This Notebook

This notebook answers one main question:

**What data do we need before building the optimization model?**

The logic of this notebook is:

1. collect and clean regional data,
2. estimate biomass supply and ethanol demand,
3. calculate transportation distances,
4. assess candidate locations,
5. export clean optimization inputs for Notebook 02.

<div>
<svg viewBox="0 0 900 170" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs><style>.b{fill:#eef3f8;stroke:#5b7ea4;stroke-width:1.5}.t{font:14px sans-serif;fill:#222}.h{font:600 14px sans-serif;fill:#222}</style></defs>
  <rect x="10" y="50" width="150" height="70" rx="8" class="b"/>
  <text x="85" y="78" text-anchor="middle" class="h">Raw regional data</text>
  <text x="85" y="99" text-anchor="middle" class="t">population, corn, fuel,</text>
  <text x="85" y="116" text-anchor="middle" class="t">county geometry</text>
  <rect x="190" y="50" width="150" height="70" rx="8" class="b"/>
  <text x="265" y="78" text-anchor="middle" class="h">Supply and demand</text>
  <text x="265" y="99" text-anchor="middle" class="t">available biomass</text>
  <text x="265" y="116" text-anchor="middle" class="t">estimated ethanol demand</text>
  <rect x="370" y="50" width="150" height="70" rx="8" class="b"/>
  <text x="445" y="78" text-anchor="middle" class="h">Distance matrices</text>
  <text x="445" y="99" text-anchor="middle" class="t">biomass distances</text>
  <text x="445" y="116" text-anchor="middle" class="t">ethanol distances</text>
  <rect x="550" y="50" width="150" height="70" rx="8" class="b"/>
  <text x="625" y="78" text-anchor="middle" class="h">Candidate assessment</text>
  <text x="625" y="99" text-anchor="middle" class="t">accessibility + MCDM</text>
  <text x="625" y="116" text-anchor="middle" class="t">ranking insight</text>
  <rect x="730" y="50" width="160" height="70" rx="8" class="b"/>
  <text x="810" y="78" text-anchor="middle" class="h">Processed model inputs</text>
  <text x="810" y="99" text-anchor="middle" class="t">clean CSV files for</text>
  <text x="810" y="116" text-anchor="middle" class="t">optimization</text>
  <path d="M160 85 H190 M340 85 H370 M520 85 H550 M700 85 H730" stroke="#5b7ea4" stroke-width="2" fill="none"/>
  <path d="M182 80 L190 85 L182 90 M362 80 L370 85 L362 90 M542 80 L550 85 L542 90 M722 80 L730 85 L722 90" stroke="#5b7ea4" stroke-width="2" fill="none"/>
</svg>
</div>
'''),
md_cell(r'''## Data Logic Behind Notebook 01

The notebook is not just collecting data. It is **transforming regional observations into optimization parameters**.

| Real-world quantity | Notebook 01 output | Used later as |
|---|---|---|
| County corn production | available biomass | $B_i$ |
| County population and fuel usage | ethanol demand | $D_k$ |
| County coordinates / polygons | transportation distances | $d^B_{ir}, d^E_{rk}$ |
| 50 km rule | eligible routes | $A_{ir}$ |
| Accessibility indicators | suitability score | supporting analysis |

<div>
<svg viewBox="0 0 820 230" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs><style>.bx{fill:#f7f9fb;stroke:#6f8ea8;stroke-width:1.4}.tx{font:13px sans-serif;fill:#222}.hd{font:600 14px sans-serif;fill:#222}</style></defs>
  <rect x="20" y="20" width="220" height="60" rx="8" class="bx"/>
  <text x="130" y="45" text-anchor="middle" class="hd">Biomass estimation</text>
  <text x="130" y="64" text-anchor="middle" class="tx">corn production → residue →</text>
  <text x="130" y="80" text-anchor="middle" class="tx">available biomass</text>
  <rect x="300" y="20" width="220" height="60" rx="8" class="bx"/>
  <text x="410" y="45" text-anchor="middle" class="hd">Demand estimation</text>
  <text x="410" y="64" text-anchor="middle" class="tx">state fuel use + county population</text>
  <text x="410" y="80" text-anchor="middle" class="tx">→ county ethanol demand</text>
  <rect x="580" y="20" width="220" height="60" rx="8" class="bx"/>
  <text x="690" y="45" text-anchor="middle" class="hd">Geographical processing</text>
  <text x="690" y="64" text-anchor="middle" class="tx">centroids / boundaries →</text>
  <text x="690" y="80" text-anchor="middle" class="tx">distance matrices and eligibility</text>
  <rect x="170" y="135" width="480" height="70" rx="10" class="bx"/>
  <text x="410" y="160" text-anchor="middle" class="hd">Outputs exported to Notebook 02</text>
  <text x="410" y="181" text-anchor="middle" class="tx">regional_data.csv • biomass_distances.csv • ethanol_distances.csv</text>
  <text x="410" y="198" text-anchor="middle" class="tx">eligible_routes.csv • candidate_assessment.csv • model_parameters.csv • capacity_options.csv</text>
  <path d="M130 80 V120 H410 V135 M410 80 V135 M690 80 V120 H410" stroke="#6f8ea8" stroke-width="2" fill="none"/>
</svg>
</div>
'''),
]

NB2 = [
md_cell(r'''<!-- EXPLANATORY-DIAGRAMS-NB2 -->
## Conceptual Guide — What Notebook 02 Is Doing

This notebook answers one question:

**Given the prepared data, what is the minimum-cost feasible supply chain design?**

<div>
<svg viewBox="0 0 920 180" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs><style>.b{fill:#eef4fb;stroke:#5c7da0;stroke-width:1.5}.t{font:14px sans-serif;fill:#222}.h{font:600 14px sans-serif;fill:#222}</style></defs>
  <rect x="15" y="55" width="160" height="70" rx="8" class="b"/>
  <text x="95" y="82" text-anchor="middle" class="h">Load inputs</text>
  <text x="95" y="103" text-anchor="middle" class="t">$B_i, D_k, d_{ir}, A_{ir}$</text>
  <rect x="200" y="55" width="160" height="70" rx="8" class="b"/>
  <text x="280" y="82" text-anchor="middle" class="h">Define variables</text>
  <text x="280" y="103" text-anchor="middle" class="t">$X, W, Z, Y, P$</text>
  <rect x="385" y="55" width="160" height="70" rx="8" class="b"/>
  <text x="465" y="82" text-anchor="middle" class="h">Build objective</text>
  <text x="465" y="103" text-anchor="middle" class="t">minimize annual cost</text>
  <rect x="570" y="55" width="160" height="70" rx="8" class="b"/>
  <text x="650" y="82" text-anchor="middle" class="h">Add constraints</text>
  <text x="650" y="103" text-anchor="middle" class="t">feasibility logic</text>
  <rect x="755" y="55" width="150" height="70" rx="8" class="b"/>
  <text x="830" y="82" text-anchor="middle" class="h">Solve MILP</text>
  <text x="830" y="103" text-anchor="middle" class="t">optimal baseline</text>
  <path d="M175 90 H200 M360 90 H385 M545 90 H570 M730 90 H755" stroke="#5c7da0" stroke-width="2" fill="none"/>
  <path d="M192 85 L200 90 L192 95 M377 85 L385 90 L377 95 M562 85 L570 90 L562 95 M747 85 L755 90 L747 95" stroke="#5c7da0" stroke-width="2" fill="none"/>
</svg>
</div>
'''),
md_cell(r'''## Formulation Logic in One Picture

The model combines **known information**, **unknown decisions**, **an economic goal**, and **real-world restrictions**.

<div>
<svg viewBox="0 0 820 300" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs><style>.bx{fill:#f7f9fb;stroke:#5b7ea4;stroke-width:1.4}.tx{font:13px sans-serif;fill:#222}.hd{font:600 14px sans-serif;fill:#222}</style></defs>
  <rect x="45" y="20" width="220" height="65" rx="8" class="bx"/>
  <text x="155" y="47" text-anchor="middle" class="hd">Known inputs</text>
  <text x="155" y="66" text-anchor="middle" class="tx">supply, demand, distances, costs</text>
  <rect x="300" y="20" width="220" height="65" rx="8" class="bx"/>
  <text x="410" y="47" text-anchor="middle" class="hd">Decision variables</text>
  <text x="410" y="66" text-anchor="middle" class="tx">$X_{ir}, W_{rk}, Z_r, Y_{rq}, P_{ir}$</text>
  <rect x="555" y="20" width="220" height="65" rx="8" class="bx"/>
  <text x="665" y="47" text-anchor="middle" class="hd">Objective</text>
  <text x="665" y="66" text-anchor="middle" class="tx">minimize total annual cost</text>
  <rect x="175" y="140" width="470" height="90" rx="10" class="bx"/>
  <text x="410" y="166" text-anchor="middle" class="hd">Constraints</text>
  <text x="410" y="187" text-anchor="middle" class="tx">resource availability • shipment bounds • production balance</text>
  <text x="410" y="205" text-anchor="middle" class="tx">capacity limits • demand satisfaction • route eligibility</text>
  <text x="410" y="223" text-anchor="middle" class="tx">non-negativity • binary facility and route decisions</text>
  <rect x="250" y="250" width="320" height="35" rx="8" class="bx"/>
  <text x="410" y="272" text-anchor="middle" class="hd">MILP solved by JuMP + CPLEX</text>
  <path d="M265 52 H300 M520 52 H555 M410 85 V140 M410 230 V250" stroke="#5b7ea4" stroke-width="2" fill="none"/>
</svg>
</div>
'''),
md_cell(r'''## Strategic and Operational Decisions

| Strategic decisions | Meaning |
|---|---|
| $Y_{rq}$ | choose a location and capacity |
| $P_{ir}$ | activate a biomass connection |

| Operational decisions | Meaning |
|---|---|
| $X_{ir}$ | biomass sent from county $i$ to refinery $r$ |
| $Z_r$ | ethanol output at refinery $r$ |
| $W_{rk}$ | ethanol sent from refinery $r$ to market $k$ |

<div>
<svg viewBox="0 0 820 170" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs><style>.b1{fill:#edf3ff;stroke:#4c78a8;stroke-width:1.4}.b2{fill:#eefaf1;stroke:#4f9a62;stroke-width:1.4}.tx{font:13px sans-serif;fill:#222}.hd{font:600 14px sans-serif;fill:#222}</style></defs>
  <rect x="35" y="35" width="210" height="90" rx="10" class="b1"/>
  <text x="140" y="60" text-anchor="middle" class="hd">Strategic layer</text>
  <text x="140" y="82" text-anchor="middle" class="tx">Which facilities exist?</text>
  <text x="140" y="101" text-anchor="middle" class="tx">Which routes may be used?</text>
  <text x="140" y="118" text-anchor="middle" class="tx">($Y$ and $P$)</text>
  <rect x="310" y="35" width="210" height="90" rx="10" class="b2"/>
  <text x="415" y="60" text-anchor="middle" class="hd">Operational layer</text>
  <text x="415" y="82" text-anchor="middle" class="tx">How much biomass flows?</text>
  <text x="415" y="101" text-anchor="middle" class="tx">How much is produced and shipped?</text>
  <text x="415" y="118" text-anchor="middle" class="tx">($X$, $Z$, and $W$)</text>
  <rect x="585" y="35" width="200" height="90" rx="10" class="b1"/>
  <text x="685" y="60" text-anchor="middle" class="hd">Final output</text>
  <text x="685" y="82" text-anchor="middle" class="tx">optimal network design</text>
  <text x="685" y="101" text-anchor="middle" class="tx">and annual cost</text>
  <path d="M245 80 H310 M520 80 H585" stroke="#5c7da0" stroke-width="2" fill="none"/>
</svg>
</div>
'''),
]

NB3 = [
md_cell(r'''<!-- EXPLANATORY-DIAGRAMS-NB3 -->
## Why Notebook 03 Exists

Notebook 02 gives an optimal solution. Notebook 03 asks:

**Can we trust that solution mathematically?**

<div>
<svg viewBox="0 0 900 175" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs><style>.b{fill:#eef4fb;stroke:#5c7da0;stroke-width:1.5}.t{font:14px sans-serif;fill:#222}.h{font:600 14px sans-serif;fill:#222}</style></defs>
  <rect x="15" y="55" width="150" height="70" rx="8" class="b"/>
  <text x="90" y="82" text-anchor="middle" class="h">Load baseline</text>
  <text x="90" y="103" text-anchor="middle" class="t">solution and inputs</text>
  <rect x="190" y="55" width="150" height="70" rx="8" class="b"/>
  <text x="265" y="82" text-anchor="middle" class="h">Check constraints</text>
  <text x="265" y="103" text-anchor="middle" class="t">is the solution feasible?</text>
  <rect x="365" y="55" width="150" height="70" rx="8" class="b"/>
  <text x="440" y="82" text-anchor="middle" class="h">Recalculate cost</text>
  <text x="440" y="103" text-anchor="middle" class="t">objective verification</text>
  <rect x="540" y="55" width="150" height="70" rx="8" class="b"/>
  <text x="615" y="82" text-anchor="middle" class="h">LP relaxation</text>
  <text x="615" y="103" text-anchor="middle" class="t">lower bound / gap</text>
  <rect x="715" y="55" width="170" height="70" rx="8" class="b"/>
  <text x="800" y="82" text-anchor="middle" class="h">Validation summary</text>
  <text x="800" y="103" text-anchor="middle" class="t">PASS / REVIEW</text>
  <path d="M165 90 H190 M340 90 H365 M515 90 H540 M690 90 H715" stroke="#5c7da0" stroke-width="2" fill="none"/>
  <path d="M182 85 L190 90 L182 95 M357 85 L365 90 L357 95 M532 85 L540 90 L532 95 M707 85 L715 90 L707 95" stroke="#5c7da0" stroke-width="2" fill="none"/>
</svg>
</div>
'''),
md_cell(r'''## Main Validation Logic

The validation notebook does **independent checks** on the solution from Notebook 02.

### A. Constraint feasibility
Substitute the optimized values into every equation and check that violations are zero (within tolerance).

### B. Slack analysis
Measure how close each constraint is to becoming tight.

### C. Objective verification
Recompute the cost from exported decision variables and compare it with the solver value.

### D. LP relaxation
Relax binary variables to continuous values and verify that the relaxed objective gives a lower bound.

<div>
<svg viewBox="0 0 800 250" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs><style>.bx{fill:#f7f9fb;stroke:#5b7ea4;stroke-width:1.4}.tx{font:13px sans-serif;fill:#222}.hd{font:600 14px sans-serif;fill:#222}</style></defs>
  <rect x="50" y="30" width="200" height="60" rx="8" class="bx"/>
  <text x="150" y="56" text-anchor="middle" class="hd">Constraint checks</text>
  <text x="150" y="75" text-anchor="middle" class="tx">feasibility of each equation</text>
  <rect x="300" y="30" width="200" height="60" rx="8" class="bx"/>
  <text x="400" y="56" text-anchor="middle" class="hd">Objective check</text>
  <text x="400" y="75" text-anchor="middle" class="tx">recalculate total cost</text>
  <rect x="550" y="30" width="200" height="60" rx="8" class="bx"/>
  <text x="650" y="56" text-anchor="middle" class="hd">LP relaxation</text>
  <text x="650" y="75" text-anchor="middle" class="tx">lower bound and gap</text>
  <rect x="230" y="150" width="340" height="65" rx="10" class="bx"/>
  <text x="400" y="177" text-anchor="middle" class="hd">Validated baseline model</text>
  <text x="400" y="196" text-anchor="middle" class="tx">ready for computational analysis and extension</text>
  <path d="M150 90 V125 H400 V150 M400 90 V150 M650 90 V125 H400" stroke="#5b7ea4" stroke-width="2" fill="none"/>
</svg>
</div>
'''),
md_cell(r'''## LP Relaxation and Integrality Gap — Visual Meaning

<div>
<svg viewBox="0 0 820 180" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs><style>.tx{font:13px sans-serif;fill:#222}.hd{font:600 14px sans-serif;fill:#222}</style></defs>
  <path d="M40 100 H780" stroke="#888" stroke-width="2"/>
  <line x1="150" y1="55" x2="150" y2="110" stroke="#3975ac" stroke-dasharray="4 3"/>
  <polygon points="150,100 158,108 150,116 142,108" fill="#3975ac"/>
  <text x="150" y="38" text-anchor="middle" class="hd" fill="#3975ac">LP optimum</text>
  <text x="150" y="54" text-anchor="middle" class="tx">lower bound</text>
  <line x1="620" y1="55" x2="620" y2="110" stroke="#43876c" stroke-dasharray="4 3"/>
  <circle cx="620" cy="100" r="6" fill="#43876c"/>
  <text x="620" y="38" text-anchor="middle" class="hd" fill="#43876c">MILP optimum</text>
  <text x="620" y="54" text-anchor="middle" class="tx">actual integer solution</text>
  <path d="M150 125 V140 H620 V125" stroke="#444" fill="none"/>
  <text x="385" y="160" text-anchor="middle" class="hd">Integrality gap</text>
</svg>
</div>

The LP optimum is mathematically cheaper because fractional facility and route decisions are allowed. The MILP optimum is more realistic because the binary decisions are enforced.
'''),
]

NB4 = [
md_cell(r'''<!-- EXPLANATORY-DIAGRAMS-NB4 -->
## How to Read Notebook 04

Notebook 04 asks:

**How does the optimized network behave when assumptions change?**

<div>
<svg viewBox="0 0 920 180" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs><style>.b{fill:#eef4fb;stroke:#5c7da0;stroke-width:1.5}.t{font:14px sans-serif;fill:#222}.h{font:600 14px sans-serif;fill:#222}</style></defs>
  <rect x="15" y="55" width="150" height="70" rx="8" class="b"/>
  <text x="90" y="82" text-anchor="middle" class="h">Validated model</text>
  <text x="90" y="103" text-anchor="middle" class="t">baseline from 02–03</text>
  <rect x="190" y="55" width="150" height="70" rx="8" class="b"/>
  <text x="265" y="82" text-anchor="middle" class="h">Change inputs</text>
  <text x="265" y="103" text-anchor="middle" class="t">supply, demand, cost, radius</text>
  <rect x="365" y="55" width="150" height="70" rx="8" class="b"/>
  <text x="440" y="82" text-anchor="middle" class="h">Reoptimize</text>
  <text x="440" y="103" text-anchor="middle" class="t">solve new scenarios</text>
  <rect x="540" y="55" width="150" height="70" rx="8" class="b"/>
  <text x="615" y="82" text-anchor="middle" class="h">Compare outputs</text>
  <text x="615" y="103" text-anchor="middle" class="t">cost, facilities, capacity</text>
  <rect x="715" y="55" width="170" height="70" rx="8" class="b"/>
  <text x="800" y="82" text-anchor="middle" class="h">Interpret risk</text>
  <text x="800" y="103" text-anchor="middle" class="t">uncertainty and reliability</text>
  <path d="M165 90 H190 M340 90 H365 M515 90 H540 M690 90 H715" stroke="#5c7da0" stroke-width="2" fill="none"/>
</svg>
</div>
'''),
md_cell(r'''## Two Types of Analysis in Notebook 04

| Type | Main idea |
|---|---|
| Sensitivity analysis | change one parameter at a time and reoptimize |
| Scenario / uncertainty analysis | change several inputs together and study risk |

<div>
<svg viewBox="0 0 820 220" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs><style>.bx{fill:#f7f9fb;stroke:#5b7ea4;stroke-width:1.4}.tx{font:13px sans-serif;fill:#222}.hd{font:600 14px sans-serif;fill:#222}</style></defs>
  <rect x="40" y="30" width="300" height="140" rx="10" class="bx"/>
  <text x="190" y="55" text-anchor="middle" class="hd">Sensitivity analysis</text>
  <text x="190" y="80" text-anchor="middle" class="tx">One parameter changes</text>
  <text x="190" y="100" text-anchor="middle" class="tx">others stay fixed</text>
  <text x="190" y="125" text-anchor="middle" class="tx">Example:</text>
  <text x="190" y="145" text-anchor="middle" class="tx">radius = 25, 50, 75, 100 km</text>
  <rect x="480" y="30" width="300" height="140" rx="10" class="bx"/>
  <text x="630" y="55" text-anchor="middle" class="hd">Scenario analysis</text>
  <text x="630" y="80" text-anchor="middle" class="tx">Several inputs move together</text>
  <text x="630" y="100" text-anchor="middle" class="tx">to represent uncertainty</text>
  <text x="630" y="125" text-anchor="middle" class="tx">Example:</text>
  <text x="630" y="145" text-anchor="middle" class="tx">low supply + high demand</text>
</svg>
</div>
'''),
md_cell(r'''## Fixed vs Adaptive Decisions Under Uncertainty

In the uncertainty section, we keep **facility locations and capacities fixed** and allow **operational flows to adapt**.

<div>
<svg viewBox="0 0 820 165" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs><style>.b1{fill:#edf3ff;stroke:#4c78a8;stroke-width:1.4}.b2{fill:#eefaf1;stroke:#4f9a62;stroke-width:1.4}.tx{font:13px sans-serif;fill:#222}.hd{font:600 14px sans-serif;fill:#222}</style></defs>
  <rect x="50" y="35" width="300" height="90" rx="10" class="b1"/>
  <text x="200" y="60" text-anchor="middle" class="hd">Fixed strategic decisions</text>
  <text x="200" y="82" text-anchor="middle" class="tx">$Y_{rq}$ stays fixed</text>
  <text x="200" y="102" text-anchor="middle" class="tx">same network design across scenarios</text>
  <rect x="470" y="35" width="300" height="90" rx="10" class="b2"/>
  <text x="620" y="60" text-anchor="middle" class="hd">Adaptive operational decisions</text>
  <text x="620" y="82" text-anchor="middle" class="tx">$X_{ir}, Z_r, W_{rk}, P_{ir}$ may change</text>
  <text x="620" y="102" text-anchor="middle" class="tx">to react to the scenario</text>
  <path d="M350 80 H470" stroke="#5c7da0" stroke-width="2" fill="none"/>
  <text x="410" y="70" text-anchor="middle" class="tx">evaluate resilience</text>
</svg>
</div>
'''),
]

NB5 = [
md_cell(r'''<!-- EXPLANATORY-DIAGRAMS-NB5 -->
## What Notebook 05 Adds

This notebook is our research extension.

It asks:

**How do centralized and decentralized network designs compare?**

<div>
<svg viewBox="0 0 900 190" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs><style>.b{fill:#eef4fb;stroke:#5c7da0;stroke-width:1.5}.t{font:14px sans-serif;fill:#222}.h{font:600 14px sans-serif;fill:#222}</style></defs>
  <rect x="25" y="55" width="180" height="80" rx="8" class="b"/>
  <text x="115" y="85" text-anchor="middle" class="h">Unrestricted design</text>
  <text x="115" y="108" text-anchor="middle" class="t">original baseline MILP</text>
  <rect x="240" y="55" width="180" height="80" rx="8" class="b"/>
  <text x="330" y="85" text-anchor="middle" class="h">Centralized</text>
  <text x="330" y="108" text-anchor="middle" class="t">exactly one facility</text>
  <rect x="455" y="55" width="180" height="80" rx="8" class="b"/>
  <text x="545" y="85" text-anchor="middle" class="h">Decentralized</text>
  <text x="545" y="108" text-anchor="middle" class="t">two or more facilities</text>
  <rect x="670" y="55" width="200" height="80" rx="8" class="b"/>
  <text x="770" y="85" text-anchor="middle" class="h">Compare and interpret</text>
  <text x="770" y="108" text-anchor="middle" class="t">cost, maps, reliability</text>
  <path d="M205 95 H240 M420 95 H455 M635 95 H670" stroke="#5c7da0" stroke-width="2" fill="none"/>
</svg>
</div>
'''),
md_cell(r'''## Centralized vs Decentralized — Intuition

<div>
<svg viewBox="0 0 820 250" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs><style>.bx{fill:#f7f9fb;stroke:#5b7ea4;stroke-width:1.4}.tx{font:13px sans-serif;fill:#222}.hd{font:600 14px sans-serif;fill:#222}</style></defs>
  <rect x="40" y="30" width="320" height="170" rx="10" class="bx"/>
  <text x="200" y="55" text-anchor="middle" class="hd">Centralized network</text>
  <circle cx="200" cy="115" r="18" fill="#4c78a8"/>
  <circle cx="110" cy="85" r="8" fill="#999"/><circle cx="95" cy="130" r="8" fill="#999"/><circle cx="125" cy="165" r="8" fill="#999"/>
  <circle cx="290" cy="85" r="8" fill="#999"/><circle cx="305" cy="130" r="8" fill="#999"/><circle cx="275" cy="165" r="8" fill="#999"/>
  <line x1="110" y1="85" x2="200" y2="115" stroke="#777"/><line x1="95" y1="130" x2="200" y2="115" stroke="#777"/><line x1="125" y1="165" x2="200" y2="115" stroke="#777"/>
  <line x1="290" y1="85" x2="200" y2="115" stroke="#777"/><line x1="305" y1="130" x2="200" y2="115" stroke="#777"/><line x1="275" y1="165" x2="200" y2="115" stroke="#777"/>
  <text x="200" y="220" text-anchor="middle" class="tx">fewer facilities, stronger economies of scale,</text>
  <text x="200" y="238" text-anchor="middle" class="tx">but potentially longer transportation distances</text>
  <rect x="460" y="30" width="320" height="170" rx="10" class="bx"/>
  <text x="620" y="55" text-anchor="middle" class="hd">Decentralized network</text>
  <circle cx="560" cy="105" r="14" fill="#4f9a62"/>
  <circle cx="675" cy="115" r="14" fill="#4f9a62"/>
  <circle cx="620" cy="160" r="14" fill="#4f9a62"/>
  <circle cx="505" cy="78" r="8" fill="#999"/><circle cx="505" cy="145" r="8" fill="#999"/>
  <circle cx="735" cy="78" r="8" fill="#999"/><circle cx="735" cy="145" r="8" fill="#999"/>
  <line x1="505" y1="78" x2="560" y2="105" stroke="#777"/><line x1="505" y1="145" x2="560" y2="105" stroke="#777"/>
  <line x1="735" y1="78" x2="675" y2="115" stroke="#777"/><line x1="735" y1="145" x2="675" y2="115" stroke="#777"/>
  <line x1="620" y1="205" x2="620" y2="174" stroke="#777"/>
  <text x="620" y="220" text-anchor="middle" class="tx">more facilities, lower transportation burden,</text>
  <text x="620" y="238" text-anchor="middle" class="tx">but possibly higher facility costs</text>
</svg>
</div>
'''),
md_cell(r'''## Main Comparison Logic

The objective function is unchanged. We only add extra constraints on the number of selected facilities.

| Design | Added restriction |
|---|---|
| Unrestricted | none |
| Centralized | $
\sum_r\sum_q Y_{rq}=1$ |
| Decentralized | $
\sum_r\sum_q Y_{rq}\ge 2$ |

The notebook then compares:

- total cost,
- cost components,
- selected locations and capacities,
- geographical allocation patterns,
- reliability under uncertainty.
'''),
]

CONTENT = {
    '01_Data_Preparation.ipynb': NB1,
    '02_Optimization_Model.ipynb': NB2,
    '03_Model_Validation.ipynb': NB3,
    '04_Computational_Analysis.ipynb': NB4,
    '05_Model_Extension.ipynb': NB5,
}
MARKERS = {
    '01_Data_Preparation.ipynb': 'EXPLANATORY-DIAGRAMS-NB1',
    '02_Optimization_Model.ipynb': 'EXPLANATORY-DIAGRAMS-NB2',
    '03_Model_Validation.ipynb': 'EXPLANATORY-DIAGRAMS-NB3',
    '04_Computational_Analysis.ipynb': 'EXPLANATORY-DIAGRAMS-NB4',
    '05_Model_Extension.ipynb': 'EXPLANATORY-DIAGRAMS-NB5',
}


def process_notebook(path_str):
    path = Path(path_str)
    if not path.exists():
        return f"{path.name}: not found, skipped."
    with path.open('r', encoding='utf-8') as f:
        nb = json.load(f)
    marker = MARKERS[path.name]
    if has_marker(nb, marker):
        return f"{path.name}: explanatory diagrams already present."
    # backup
    backup_dir = Path(tempfile.mkdtemp(prefix='bioethanol_diagram_backup_'))
    shutil.copy2(path, backup_dir / path.name)
    insert_after_intro(nb, CONTENT[path.name])
    with path.open('w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1)
    return f"{path.name}: added {len(CONTENT[path.name])} explanatory markdown cells. Backup: {backup_dir}"


if __name__ == '__main__':
    for nb in NOTEBOOKS:
        print(process_notebook(nb))
