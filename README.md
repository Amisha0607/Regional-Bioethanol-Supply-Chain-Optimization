# Southern Minnesota bioethanol supply chain optimization

Starter workspace for the ChEn/MatS 5801 course project. The goal is to implement a regional adaptation of Wang et al. (2024), validate it, compare its behavior with the published case study, and only then study centralized versus decentralized refinery networks.

## Getting started (Julia in Jupyter)

1. Extract this ZIP and open the `Bioethanol_Optimization` folder in Jupyter.
2. Open `01_Data_Preparation.ipynb` and select your installed Julia kernel (the metadata suggests Julia 1.12; select your actual Julia kernel if different).
3. Ensure the working directory shown by `pwd()` is this project folder. Run the first setup cell once; it activates a local Julia project and installs the needed packages. This creates `Project.toml` and `Manifest.toml` locally.
4. Run the imports and raw-data checks. Each subsequent notebook activates the same local project.
5. CPLEX requires a working local CPLEX installation/license. Installing the Julia wrapper alone is not sufficient. Run the solver smoke test in Notebook 02. If the test fails, diagnose the existing installation before proceeding.
6. Work through the numbered notebooks in order. Restart the kernel and rerun from top to bottom to verify reproducibility when the project is finished.

If the Julia kernel is missing, open a Julia REPL, run `using Pkg; Pkg.add("IJulia")`, then `using IJulia; IJulia.notebook()` from this project folder.

## Notebook sequence

- 01: data inspection, biomass and demand estimation, geographical distance calculation, candidate screening.
- 02: mathematical formulation, CPLEX check, reusable MILP and baseline.
- 03: independent checks, feasible/infeasible test instances, LP relaxation.
- 04: adapted scenario reliability, residue retention sensitivity, paper comparison.
- 05: centralized versus decentralized extension, with optional transportation and radius sensitivity.

## Data status and provenance

`data/raw/` contains seven unchanged CSV extracts from the earlier raw-input ZIP and its original source register (`README.txt`). These are not original untouched agency downloads. No processed results are supplied. Keep the raw inputs unchanged and save calculated data in `data/processed/`.

The historical 2021 corn records still require source verification; the three annual corn observations are insufficient for robust extreme-quantile estimation. County ethanol demand is not directly measured, geographic bounds are not precise site locations, and the full GIS exclusion layers and VMT workbook are not supplied. The reference paper uses straight-line distances; road distances are not required for the baseline. County-level screening is an adaptation rather than parcel-level GIS validation. Distinguish published coefficients, estimates and assumptions. See the raw source register for URLs and details.

## Reference
Wang et al. (2024), Journal of Environmental Management, 351, 119883. https://doi.org/10.1016/j.jenvman.2023.119883
Use the main paper and supplementary Table S1 already supplied separately. The notebooks are scaffolds, not a solved case study.
