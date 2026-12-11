# Regional Bioethanol Supply Chain Optimization

![Julia](https://img.shields.io/badge/Language-Julia-9558B2)
![JuMP](https://img.shields.io/badge/Modeling-JuMP-blue)
![CPLEX](https://img.shields.io/badge/Solver-IBM%20CPLEX-054ADA)
![MILP](https://img.shields.io/badge/Optimization-MILP-green)
![GIS](https://img.shields.io/badge/Analysis-Geospatial-2E8B57)
![Validation](https://img.shields.io/badge/Method-LP%20Relaxation-3975ac)
![Status](https://img.shields.io/badge/Status-Results%20Under%20Review-orange)

## Project Overview

This project develops a mathematical optimization framework for regional bioethanol supply chain network design, integrating geographical information, agricultural resource availability, market demand, and techno-economic considerations.

The framework investigates optimal facility locations, capacity selection, resource allocation, and transportation decisions through mixed-integer linear programming (MILP).

The study adapts an existing research methodology to a 13-county regional case study in Southern Minnesota, using 2023 as the baseline year.

The primary focus is on mathematical formulation, independent model validation, computational experiments, and the comparative assessment of centralized and decentralized supply chain configurations under uncertainty.

## Research Objectives

- Develop a geographically informed supply chain optimization framework.
- Determine optimal refinery locations and capacity configurations.
- Minimize annual supply chain costs under operational and geographical constraints.
- Independently validate mathematical feasibility and objective function calculations.
- Investigate LP relaxation, integrality gap, and solver optimality.
- Evaluate the sensitivity of optimization decisions to key model parameters.
- Assess network performance under uncertainty.
- Compare centralized and decentralized supply chain configurations.

## Methodological Framework

```mermaid
flowchart TD
    A[Regional Data Collection] --> B[Data Validation and Integration]
    B --> C[Biomass Supply and Demand Estimation]
    C --> D[Geographical Transportation Network]
    D --> E[Candidate Location Assessment]
    E --> F[Mathematical MILP Formulation]
    F --> G[Baseline Optimization]

    G --> V[Independent Model Validation]

    V --> V1[Constraint Feasibility]
    V --> V2[Objective Verification]
    V --> V3[LP Relaxation and Integrality Gap]
    V --> V4[Benchmark and Geographical Audit]

    V1 --> H[Computational Analysis]
    V2 --> H
    V3 --> H
    V4 --> H

    H --> H1[Parameter Sensitivity]
    H --> H2[Scenario Analysis]
    H --> H3[Quantile-Based Risk Assessment]

    H1 --> I[Research Extension]
    H2 --> I
    H3 --> I

    I --> I1[Centralized Networks]
    I --> I2[Decentralized Networks]
    I --> I3[Small-Scale Decentralized Networks]

    I1 --> J[Comparative Assessment]
    I2 --> J
    I3 --> J

    classDef completed fill:#d4edda,stroke:#43876c,color:#222
    classDef mathematical fill:#dbeafe,stroke:#3975ac,color:#222
    classDef review fill:#fff1d6,stroke:#b58935,color:#222

    class A,B,C,D,E completed
    class F,G,V,V1,V2,V3,V4 mathematical
    class H,H1,H2,H3,I,I1,I2,I3,J review
```

The computational framework is implemented across five interconnected notebooks. Mathematical validation and computational findings are currently under review.

---

## Geospatial Analysis & Visualization

The regional analysis incorporates county-level agricultural production, estimated market demand, geographical accessibility, and candidate refinery suitability.

Geographical visualizations are generated programmatically using Julia and county boundary polygons.

### Regional Resource and Demand Distribution

| Biomass Availability | Ethanol Demand |
|:---:|:---:|
| ![Biomass Availability](results/maps/biomass_availability_map.png) | ![Ethanol Demand](results/maps/ethanol_demand_map.png) |

The geographical distribution of biomass availability and market demand highlights spatial differences between resource-rich and demand-intensive counties.

These differences motivate the need for coordinated facility location, capacity selection, and transportation optimization.

### Spatial Demand Intensity and Candidate Suitability

| Geographical Demand Heatmap | MCDM Suitability |
|:---:|:---:|
| ![Demand Heatmap](results/maps/ethanol_demand_smooth_map.png) | ![Candidate Suitability](results/maps/candidate_suitability_map.png) |

The continuous geographical heatmap illustrates interpolated spatial demand patterns across the study region.

The adapted multi-criteria decision-making (MCDM) assessment evaluates candidate refinery locations using:

- Accessible biomass availability.
- Biomass-weighted transportation distance.
- Demand-weighted ethanol transportation distance.

Candidate suitability scores provide preliminary logistics-based insights, while final location decisions are determined through mathematical optimization.

### Optimized Regional Supply Chain

| Optimized Biomass Utilization | Optimal Refinery Capacities |
|:---:|:---:|
| ![Biomass Utilization](results/maps/optimized_biomass_utilization_map.png) | ![Optimal Capacity](results/maps/optimized_capacity_map.png) |

These maps are generated from the baseline MILP solution obtained using Julia, JuMP, and IBM CPLEX.

The geographical results illustrate how resource utilization and facility capacity decisions vary across the study region under the modeled economic and geographical constraints.

### Geographical Modeling Considerations

- County-level spatial representation.
- Haversine-based transportation distance estimation.
- Maximum baseline biomass purchasing radius of 50 km.
- Within-county transportation distance approximation.
- Logistics-based candidate suitability assessment.
- Geographical visualization of optimized resource allocation.

The continuous heatmap represents spatial interpolation rather than observed within-county demand.

Representative county locations and estimated transportation distances do not constitute verified industrial sites or actual road-network distances.

Geographical boundary data provenance and limitations are documented in the [raw data directory](data/raw/).

---

## Mathematical Optimization

The regional supply chain is formulated as a mixed-integer linear programming problem that jointly determines strategic facility decisions and operational resource allocation decisions.

### Mathematical Formulation Framework

![Mathematical Formulation](figures/02_formulation.png)

The formulation integrates known regional parameters, unknown decision variables, economic objectives, and geographical and operational constraints.

All location, capacity, procurement, and distribution decisions are optimized simultaneously.

### Decision Variables

| Variable | Description | Type | Number |
|---|---|---|---:|
| $Y_{rq}$ | Facility location and capacity selection | Binary | 39 |
| $P_{ir}$ | Biomass transportation connection activation | Binary | 169 |
| $X_{ir}$ | Biomass allocation | Continuous | 169 |
| $Z_r$ | Annual modeled facility output | Continuous | 13 |
| $W_{rk}$ | Distribution to demand centers | Continuous | 169 |
| **Total** | | | **559** |

The baseline optimization problem contains:

- **208 binary decision variables**
- **351 continuous decision variables**
- **559 total decision variables**

These dimensions are calculated before solver presolve.

![Decision Variable Relationships](figures/02_variables.png)

### Objective Function

The objective is to minimize the total annual supply chain cost.

$$
\min F=f_1+f_2+f_3+f_4
$$

![Objective Function Structure](figures/02_objective.png)

| Component | Description |
|---|---|
| $f_1$ | Annualized capital investment cost |
| $f_2$ | Fixed and variable operating costs |
| $f_3$ | Inbound and outbound transportation costs |
| $f_4$ | Biomass procurement costs |

### Model Constraints

![Mathematical Constraints](figures/02_constraints.png)

The mathematical formulation incorporates:

| Constraint category | Purpose |
|---|---|
| Material flow | Limit resource allocation to available supply |
| Shipment bounds | Link transportation flows with binary decisions |
| Facility capacity | Enforce minimum and maximum operating capacity |
| Facility selection | Permit at most one capacity option per location |
| Distribution balance | Ensure consistency between output and distribution |
| Market demand | Satisfy estimated regional demand |
| Transportation eligibility | Restrict procurement to eligible geographical connections |
| Variable domains | Enforce non-negativity and integrality |

The baseline model retains the principal mathematical structure of Equations (6a)-(6r) of the reference study.

Regional adaptations include deterministic baseline inputs, a tightened Big-M shipment bound, a precomputed geographical eligibility matrix, and documented financing assumptions.

### Baseline Optimization Results

| Annual Cost Breakdown | Facility Capacity and Output |
|:---:|:---:|
| ![Cost Breakdown](results/baseline/cost_breakdown.png) | ![Facility Capacity](results/baseline/facility_capacity.png) |

![Biomass Utilization](results/baseline/biomass_utilization.png)

The baseline solution establishes the reference point for independent mathematical validation, sensitivity analysis, uncertainty assessment, and subsequent research extensions.

Detailed baseline outputs are available in the [baseline results directory](results/baseline/).

---

## Mathematical Model Validation

Model validation is a central component of this research.

Rather than relying solely on the optimization solver's reported status, the exported baseline decision variables are independently evaluated against the original mathematical formulation.

![Model Validation Framework](figures/03_validation.png)

### Validation Methodology

| Validation method | Mathematical purpose |
|---|---|
| Constraint residual analysis | Verify primal feasibility |
| Variable domain verification | Confirm binary and non-negativity requirements |
| Slack analysis | Identify binding and non-binding constraints |
| Independent objective verification | Recalculate the annual system cost |
| LP relaxation | Establish a mathematical lower bound |
| Integrality gap analysis | Evaluate the effect of discrete decisions |
| Solver gap verification | Assess numerical optimality evidence |
| MCDM-based benchmark | Compare optimization against a simpler selection strategy |
| Geographical audit | Identify inconsistencies in geographical model inputs |

### Constraint Feasibility and Slack Analysis

For an inequality constraint,

$$
a\leq b
$$

the constraint violation is calculated as

$$
v=\max(0,a-b).
$$

The associated slack is

$$
s=b-a.
$$

For equality constraints, the residual is calculated as

$$
v=|a-b|.
$$

Constraint residuals are evaluated independently using the exported optimization results and documented numerical tolerances.

Slack analysis provides insights into resource availability, capacity utilization, and demand satisfaction.

### Independent Objective Verification

The four objective components are recalculated using the exported decision variables in their original physical units.

$$
F_{\mathrm{calculated}}=f_1+f_2+f_3+f_4
$$

The independently calculated objective is compared with the solver-reported objective:

$$
\Delta F=
|F_{\mathrm{calculated}}-F_{\mathrm{solver}}|.
$$

This assessment helps identify potential errors in cost coefficients, summations, and numerical unit conversions.

### LP Relaxation and Integrality Gap

The original model contains binary facility and transportation decisions.

$$
Y_{rq},P_{ir}\in\{0,1\}
$$

The LP relaxation replaces these binary domains with continuous bounds:

$$
0\leq Y_{rq}\leq1
$$

$$
0\leq P_{ir}\leq1
$$

All other objective coefficients and constraints remain unchanged.

For a minimization problem:

$$
F^*_{\mathrm{LP}}\leq F^*_{\mathrm{MILP}}
$$

The percentage integrality gap is calculated as

$$
g_{\mathrm{int}}
=
100\frac{F^*_{\mathrm{MILP}}-F^*_{\mathrm{LP}}}
{|F^*_{\mathrm{MILP}}|}.
$$

The integrality gap measures the difference between the relaxed and integer optimization problems. It is distinct from the final solver optimality gap.

### Geometrical Interpretation of the Optimization Solution

The original optimization problem contains 559 decision variables, making direct visualization of its complete feasible region impossible in two dimensions.

A two-dimensional projection is therefore constructed using:

- Number of selected facilities.
- Total annual supply chain cost.

The number of facilities is defined as

$$
N=\sum_r\sum_qY_{rq}.
$$

Additional optimization experiments determine the minimum achievable cost for feasible integer facility counts.

The LP relaxation is evaluated over sampled facility counts to estimate the boundaries of a cost-limited projected feasible region.

| Projected Feasible Region | Integrality Gap |
|:---:|:---:|
| ![Projected Feasible Region](results/validation/projected_feasible_region.png) | ![Integrality Gap](results/validation/integrality_gap_visualization.png) |

The shaded region represents a sampled approximation of the projected LP feasible region. Integer markers represent optimal MILP solutions at feasible fixed facility counts.

This visualization connects the computational results with the theoretical foundations of linear and mixed-integer optimization.

### Benchmark Comparison

![Optimization Cost Comparison](results/validation/optimization_cost_comparison.png)

The unrestricted MILP solution is compared against a restricted single-facility MCDM-based benchmark.

For a feasible benchmark, the expected mathematical relationship is

$$
F^*_{\mathrm{LP}}
\leq
F^*_{\mathrm{MILP}}
\leq
F_{\mathrm{benchmark}}.
$$

### Validation Outputs

- [Constraint feasibility checks](results/validation/constraint_checks.csv)
- [Objective verification](results/validation/objective_verification.csv)
- [Solver comparison](results/validation/solver_comparison.csv)
- [Validation metrics](results/validation/validation_metrics.csv)
- [Geographical audit](results/validation/geography_audit.csv)
- [Complete validation summary](results/validation/validation_summary.csv)

Mathematical feasibility and geographical input accuracy are evaluated separately. Material input discrepancies require further review before the baseline solution is considered final.

---

## Computational Analysis

The computational analysis investigates how changes in regional, geographical, and economic parameters affect the optimized network.

### Sensitivity Analysis

![Sensitivity Analysis Framework](figures/04_sensitivity.png)

| Parameter | Experimental Settings |
|---|---|
| Biomass availability | -20%, baseline, +20% |
| Market demand | -20%, baseline, +20% |
| Purchasing radius | 25, 50, 75, 100 km |
| Inbound transportation cost | -50%, baseline, +50% |
| Outbound transportation cost | -50%, baseline, +50% |
| Residue retention | 0%, 46.23%, 74.42% |

Each experiment evaluates solver status and, where optimal, the resulting cost, facility selection, installed capacity, and resource allocation.

![Parameter Sensitivity](results/computational/parameter_sensitivity.png)

### Joint Supply and Demand Analysis

Simultaneous changes in biomass availability and market demand are evaluated to investigate interactions between supply and demand uncertainty.

![Supply Demand Heatmaps](results/computational/supply_demand_heatmaps.png)

The heatmaps illustrate changes in optimal annual cost and facility selection across different supply-demand combinations.

Infeasible configurations are distinguished from feasible optimization results.

---

## Uncertainty and Quantile-Based Risk Assessment

The uncertainty analysis adapts the quantile-based scenario methodology of the reference study.

![Fixed and Adaptive Decisions](figures/04_uncertainty.png)

### Strategic and Operational Decisions Under Uncertainty

| Fixed decisions | Adaptive decisions |
|---|---|
| Facility locations | Biomass procurement |
| Installed capacities | Transportation connections |
| Network configuration | Output and distribution allocations |

The experimental framework evaluates fixed facility configurations across 30 reproducible synthetic supply and demand scenarios.

| Uncertainty parameter | Assumption |
|---|---:|
| Supply multiplier mean | 1.00 |
| Supply standard deviation | 15% |
| Demand multiplier mean | 1.00 |
| Demand standard deviation | 10% |
| Number of scenarios | 30 |
| Demand satisfaction target | 90% |
| Reliability target | 95% |

These distributions are exploratory modeling assumptions rather than statistically calibrated forecasts.

### Empirical Risk Distributions

![Risk Distribution](results/computational/risk_cdf.png)

The empirical cumulative distribution functions evaluate the distribution of system costs and unmet demand across synthetic scenarios.

### Cost-Reliability Trade-off

![Risk Cost Tradeoff](results/computational/risk_cost_tradeoff.png)

The analysis investigates whether alternative network designs provide improved service reliability under uncertainty.

The empirical reliability target requires at least 90% demand satisfaction in at least 95% of the sampled scenarios.

With 30 scenarios, this corresponds to at least 29 successful scenarios.

The approach represents an adaptation of the original quantile-based framework rather than an exact implementation of its coordination procedure or a real-world reliability guarantee.

Detailed outputs are available in the [computational results directory](results/computational/).

---

## Research Extension — Centralized vs. Decentralized Networks

The research extension evaluates the economic and operational implications of alternative network structures.

![Centralized vs Decentralized Networks](figures/05_networks.png)

The original mathematical objective and constraints remain unchanged.

Additional facility-selection restrictions are introduced to define alternative network configurations.

Let

$$
N=\sum_r\sum_qY_{rq}
$$

represent the number of selected facilities.

| Network Configuration | Additional Restriction |
|---|---|
| Unrestricted | No additional restriction |
| Centralized | $N=1$ |
| Decentralized | $N\geq2$ |
| Small-scale decentralized | $N\geq2$ with only the smallest capacity option permitted |

### Mathematical Consistency of Restricted Models

![Feasible Set Relationships](figures/05_feasible_sets.png)

Introducing additional restrictions reduces or preserves the original feasible set.

For feasible restricted models, adding constraints cannot decrease the optimal value of a minimization problem.

$$
F^{\ast}_{\mathrm{unrestricted}}
\leq
F^{\ast}_{\mathrm{centralized}}
$$

$$
F^{\ast}_{\mathrm{unrestricted}}
\leq
F^{\ast}_{\mathrm{decentralized}}
$$

$$
F^{\ast}_{\mathrm{decentralized}}
\leq
F^{\ast}_{\mathrm{small-scale}}
$$

These mathematical relationships provide additional consistency checks for the optimization results.

The conceptual feasible-set diagram illustrates the mathematical relationship between the alternative formulations rather than a numerical projection.

### Facility Count Optimization

![Facility Count Optimization](results/extension/facility_count_cost.png)

Additional optimization experiments evaluate the minimum achievable annual cost for feasible integer facility counts.

This analysis helps explain the economic reasoning behind the network configuration selected by the unrestricted MILP.

### Economic Trade-off Analysis

![Economic Tradeoffs](results/extension/facility_count_tradeoff.png)

The economic comparison investigates trade-offs between:

- Annualized capital and fixed operating costs.
- Transportation costs.
- Variable operating and procurement costs.
- Total annual system cost.

The resulting curves are computed from optimization experiments rather than assumed economic trends.

### Comparative Cost Composition

![Design Cost Comparison](results/extension/design_cost_comparison.png)

The alternative network configurations are compared using their independently calculated cost components.

### Network Performance Under Uncertainty

Distinct feasible network configurations are also evaluated using common synthetic uncertainty scenarios.

This assessment investigates whether alternative facility configurations provide different levels of demand satisfaction and reliability under uncertain conditions.

The objective is to distinguish the lowest-cost deterministic network from networks that may provide stronger modeled reliability.

### Research Extension Outputs

- [Network comparison](results/extension/network_comparison.csv)
- [Facility count analysis](results/extension/facility_count_analysis.csv)
- [County-level design results](results/extension/county_design_results.csv)
- [Extension results directory](results/extension/)

Comparative findings are currently under review. No preferred configuration or numerical cost savings are assumed in advance.

---

## Computational Notebooks

The computational framework is organized into five interconnected research notebooks.

| Notebook | Description | Status |
|---|---|---|
| [01 — Data Preparation](01_Data_Preparation.ipynb) | Regional data integration, resource estimation, demand estimation, GIS, and MCDM | Completed |
| [02 — Mathematical Optimization](02_Optimization_Model.ipynb) | Mathematical formulation, MILP implementation, baseline solution, and geographical visualization | Completed |
| [03 — Model Validation](03_Model_Validation.ipynb) | Constraint feasibility, objective verification, LP relaxation, integrality gap, and benchmark analysis | Executed; under review |
| [04 — Computational Analysis](04_Computational_Analysis.ipynb) | Sensitivity analysis, scenario experiments, uncertainty, and risk assessment | Executed; under review |
| [05 — Model Extension](05_Model_Extension.ipynb) | Centralized versus decentralized optimization, economic trade-offs, and reliability comparison | Implemented; under review |

Each notebook incorporates mathematical explanations, presentation-style conceptual diagrams, Julia implementations, and computational visualizations.

## Repository Structure

```
Regional-Bioethanol-Supply-Chain-Optimization/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── results/
│   ├── baseline/
│   ├── maps/
│   ├── validation/
│   ├── computational/
│   └── extension/
│
├── figures/
│   └── Conceptual research diagrams
│
├── src/
│   └── geographic_maps.jl
│
├── 01_Data_Preparation.ipynb
├── 02_Optimization_Model.ipynb
├── 03_Model_Validation.ipynb
├── 04_Computational_Analysis.ipynb
├── 05_Model_Extension.ipynb
│
├── Project.toml
├── Manifest.toml
└── README.md
```

Raw data, processed optimization inputs, computational notebooks, mathematical illustrations, and generated results are maintained separately to support reproducibility and traceability.

## Technology Stack

| Technology | Application |
|---|---|
| Julia | Numerical computing |
| JuMP | Mathematical optimization modeling |
| IBM CPLEX | Mixed-integer and linear optimization |
| DataFrames.jl | Data preparation and transformation |
| CSV.jl | Data ingestion and export |
| Plots.jl | Analytical and geographical visualization |
| Python | Notebook documentation and visualization utilities |
| Jupyter Notebook | Reproducible computational analysis |
| Git | Version control |

## Data Sources

- USDA National Agricultural Statistics Service (NASS)
- U.S. Census Bureau
- U.S. Energy Information Administration (EIA)
- County-level geographical boundary datasets
- Published techno-economic research literature

Literature-based assumptions are distinguished from regional observations.

Detailed data sources, modeling assumptions, geographical approximations, and numerical transformations are documented within the computational notebooks and associated data files.

## Reproducibility

The computational notebooks are designed to be executed sequentially using a Julia-enabled Jupyter environment.

The project dependencies are documented in `Project.toml` and `Manifest.toml`.

A configured IBM CPLEX installation is required for the optimization experiments.

Execution order:

1. Regional data preparation.
2. Mathematical formulation and baseline optimization.
3. Independent mathematical validation.
4. Computational and uncertainty analysis.
5. Research extension.

Intermediate optimization inputs and results are exported as CSV files, allowing subsequent notebooks to reuse existing computational outputs.

The conceptual diagrams are static illustrations and require no additional optimization runs.

---

## Project Roadmap

### Regional Data and Geographical Analysis

- [x] Regional data collection and validation
- [x] Supply and demand estimation
- [x] Geographical transportation network development
- [x] Adapted multi-criteria candidate assessment
- [x] Optimization input preparation
- [x] Geospatial heatmaps and regional visualization

### Mathematical Formulation and Optimization

- [x] Mathematical model formulation
- [x] Objective function and constraint development
- [x] Mixed-integer optimization implementation
- [x] Baseline MILP optimization
- [x] Geographical visualization of baseline results

### Mathematical Model Validation

- [x] Independent constraint validation methodology
- [x] Variable domain verification
- [x] Constraint slack analysis
- [x] Independent objective verification
- [x] LP relaxation and integrality gap analysis
- [x] Solver optimality gap assessment
- [x] Projected feasible-region visualization
- [x] MCDM-based benchmark implementation
- [x] Geographical consistency audit

### Computational Analysis

- [x] Parameter sensitivity experiments
- [x] Joint supply-demand analysis
- [x] Synthetic uncertainty scenario generation
- [x] Fixed-network performance evaluation
- [x] Quantile-based risk assessment
- [x] Cost-reliability trade-off visualization

### Research Extension

- [x] Centralized network formulation
- [x] Decentralized network formulation
- [x] Small-scale decentralized formulation
- [x] Facility-count optimization framework
- [x] Economic trade-off analysis
- [x] Comparative network assessment framework

### Documentation and Final Assessment

- [x] Presentation-style conceptual diagrams
- [x] Comprehensive research documentation
- [ ] Final review of numerical validation results
- [ ] Review and resolve material geographical discrepancies
- [ ] Final comparative research findings
- [ ] Research report
- [ ] Research presentation

The completed experimental milestones indicate that the corresponding computational methodology has been implemented, not that all validation checks have necessarily passed.

## Research Reference

Wang et al. (2024).

*Regional bioethanol supply chain optimization with the integration of GIS-MCDM method and quantile-based scenario analysis.*

Journal of Environmental Management, Volume 351, 119883.

[https://doi.org/10.1016/j.jenvman.2023.119883](https://doi.org/10.1016/j.jenvman.2023.119883)

## Academic Context

Developed as an academic research project for Optimization in Chemical and Energy System Engineering.

This repository represents an independent regional adaptation and extension of the referenced research methodology.

The project emphasizes:

- Mathematical optimization formulation.
- Mixed-integer linear programming.
- Independent mathematical model validation.
- Feasible-region interpretation.
- Computational optimization experiments.
- Uncertainty and sensitivity analysis.
- Comparative network design.

The framework is intended for academic and analytical purposes, with model results interpreted conditional on the documented data and assumptions.

## Project Status

**Computational Framework Implemented | Results Under Review**

All five computational notebooks have been developed, including mathematical formulation, model validation, computational analysis, geographical visualizations, and research extensions.

The final stage focuses on reviewing numerical results, validating geographical assumptions, interpreting the research findings, and preparing the academic report and presentation.
