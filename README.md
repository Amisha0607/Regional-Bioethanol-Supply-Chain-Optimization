# Regional Bioethanol Supply Chain Optimization

![Julia](https://img.shields.io/badge/Language-Julia-9558B2)
![JuMP](https://img.shields.io/badge/Modeling-JuMP-blue)
![CPLEX](https://img.shields.io/badge/Solver-IBM%20CPLEX-054ADA)
![MILP](https://img.shields.io/badge/Optimization-MILP-green)
![GIS](https://img.shields.io/badge/Analysis-Geospatial-2E8B57)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

## Project Overview

This project develops a mathematical optimization framework for regional bioethanol supply chain network design, integrating geographical information, agricultural resource availability, market demand, and techno-economic considerations.

The framework investigates optimal facility locations, capacity selection, resource allocation, and transportation decisions through mixed-integer linear programming (MILP).

The study adapts an existing research methodology to a 13-county regional case study in Southern Minnesota, using 2023 as the baseline year, and extends the analysis to evaluate alternative supply chain configurations under uncertainty.

## Research Objectives

- Develop a geographically informed supply chain optimization framework.
- Determine optimal refinery locations and capacity configurations.
- Minimize annual supply chain costs under operational and geographical constraints.
- Evaluate the impact of uncertainty on network design and operational decisions.
- Compare centralized and decentralized supply chain configurations.
- Investigate the sensitivity of optimization decisions to key model parameters.

## Methodological Framework

```mermaid
flowchart TD
    A[Regional Data Collection] --> B[Data Validation and Integration]
    B --> C[Biomass Supply and Demand Estimation]
    C --> D[Geographical Transportation Network]
    D --> E[Candidate Location Assessment]
    E --> F[MILP Formulation]
    F --> G[Baseline Optimization]
    G --> V[Mathematical Model Validation]
    V --> H[Scenario and Sensitivity Analysis]
    H --> I[Centralized vs Decentralized Networks]
    I --> J[Comparative Assessment]

    classDef completed fill:#d4edda,stroke:#43876c,color:#222
    classDef pending fill:#e8edf5,stroke:#6684a8,color:#222

    class A,B,C,D,E,F,G completed
    class V,H,I,J pending
```

## Geospatial Analysis & Visualization

The regional analysis incorporates county-level agricultural production, estimated market demand, geographical accessibility, and candidate refinery suitability.

Geographical visualizations are generated programmatically using Julia and actual county boundary polygons.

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
- Maximum biomass purchasing radius of 50 km.
- Within-county transportation distance approximation.
- Logistics-based candidate suitability assessment.
- Geographical visualization of optimized resource allocation.

The continuous heatmap represents spatial interpolation rather than observed within-county demand.

Representative county locations and estimated transportation distances do not constitute verified industrial sites or actual road-network distances. Geographical boundary data provenance and limitations are documented in the [raw data directory](data/raw/).

## Mathematical Optimization

The regional supply chain is formulated as a mixed-integer linear programming problem that jointly minimizes four major annual cost components.

$$
\min F = f_1 + f_2 + f_3 + f_4
$$

| Component | Description |
|---|---|
| Capital investment | Annualized facility establishment costs |
| Operating costs | Fixed and variable operational expenditures |
| Transportation costs | Inbound and outbound logistics costs |
| Procurement costs | Feedstock acquisition costs |

### Decision Variables

| Variable | Description | Type |
|---|---|---|
| Facility selection | Location and installed capacity decisions | Binary |
| Transportation eligibility decisions | Activation of biomass procurement connections | Binary |
| Biomass allocation | Quantity allocated from supply zones | Continuous |
| Production allocation | Annual modeled refinery output | Continuous |
| Product distribution | Quantity allocated to demand zones | Continuous |

### Model Constraints

The mathematical formulation incorporates:

- Regional resource availability.
- Transportation eligibility and shipment bounds.
- Material balance.
- Minimum and maximum facility utilization.
- Facility capacity selection.
- Market demand satisfaction.
- Non-negativity and integrality requirements.

The baseline model retains the principal mathematical structure of the reference study while introducing documented assumptions appropriate to the regional adaptation.

## Computational Notebooks

| Notebook | Description | Status |
|---|---|---|
| [01 — Data Preparation](01_Data_Preparation.ipynb) | Regional data integration, resource estimation, demand estimation, GIS, and MCDM | Completed |
| [02 — Optimization Model](02_Optimization_Model.ipynb) | Mathematical formulation, JuMP implementation, baseline MILP solution, and spatial visualization | Completed |
| 03 — Model Validation | Constraint verification, objective validation, LP relaxation, and integrality gap | Planned |
| 04 — Computational Analysis | Scenario analysis, uncertainty, and parameter sensitivity | Planned |
| 05 — Model Extension | Centralized versus decentralized supply chain configurations | Planned |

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
│   └── maps/
│
├── src/
│   └── geographic_maps.jl
│
├── 01_Data_Preparation.ipynb
├── 02_Optimization_Model.ipynb
├── Project.toml
├── Manifest.toml
└── README.md
```

Raw data, processed optimization inputs, computational notebooks, and generated results are maintained separately to support reproducibility and traceability.

## Technology Stack

| Technology | Application |
|---|---|
| Julia | Numerical computing |
| JuMP | Mathematical optimization modeling |
| IBM CPLEX | Mixed-integer optimization |
| DataFrames.jl | Data preparation and transformation |
| CSV.jl | Data ingestion and export |
| Plots.jl | Analytical and geographical visualization |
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

## Project Roadmap

### Regional Data and Geographical Analysis

- [x] Regional data collection and validation
- [x] Supply and demand estimation
- [x] Geographical transportation network development
- [x] Adapted multi-criteria candidate assessment
- [x] Optimization input preparation
- [x] Geospatial heatmaps and regional visualization

### Mathematical Optimization

- [x] Mathematical model formulation
- [x] Baseline MILP optimization
- [x] Geographical visualization of baseline results
- [ ] Independent constraint and objective validation
- [ ] LP relaxation and integrality gap analysis
- [ ] Solver performance assessment

### Computational Analysis and Research Extension

- [ ] Scenario-based uncertainty analysis
- [ ] Quantile-based scenario assessment
- [ ] Parameter sensitivity analysis
- [ ] Centralized versus decentralized network comparison
- [ ] Comparative cost and network performance assessment
- [ ] Final research conclusions

## Research Reference

Wang et al. (2024). *Regional bioethanol supply chain optimization with the integration of GIS-MCDM method and quantile-based scenario analysis.*

Journal of Environmental Management, Volume 351, 119883.

[https://doi.org/10.1016/j.jenvman.2023.119883](https://doi.org/10.1016/j.jenvman.2023.119883)

## Academic Context

Developed as an academic research project for Optimization in Chemical and Energy System Engineering.

This repository represents an independent regional adaptation and extension of the referenced research methodology.

The framework is intended for academic and analytical purposes, with model results interpreted conditional on the documented data and assumptions.

## Project Status

**Active development.** Computational notebooks, optimization experiments, geographical visualizations, and documentation are updated incrementally as the project progresses.
