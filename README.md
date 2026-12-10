# Regional Bioethanol Supply Chain Optimization

![Julia](https://img.shields.io/badge/Language-Julia-9558B2)
![JuMP](https://img.shields.io/badge/Modeling-JuMP-blue)
![CPLEX](https://img.shields.io/badge/Solver-IBM%20CPLEX-054ADA)
![MILP](https://img.shields.io/badge/Optimization-MILP-green)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

## Project Overview

This project develops a mathematical optimization framework for regional bioethanol supply chain network design, integrating geographical information, agricultural resource availability, market demand, and techno-economic considerations.

The framework investigates optimal facility locations, capacity selection, resource allocation, and transportation decisions through mixed-integer linear programming (MILP).

The study adapts an existing research methodology to a regional case study in Southern Minnesota and extends the analysis to evaluate alternative supply chain configurations under uncertainty.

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
    G --> H[Scenario and Sensitivity Analysis]
    H --> I[Centralized vs Decentralized Networks]
    I --> J[Comparative Assessment]
```

## Mathematical Optimization

The proposed model jointly considers four major cost components:

| Component | Description |
|---|---|
| Capital investment | Annualized facility establishment costs |
| Operating costs | Fixed and variable operational expenditures |
| Procurement costs | Feedstock acquisition costs |
| Transportation costs | Inbound and outbound logistics costs |

The optimization framework incorporates resource availability, facility capacity, demand satisfaction, transportation eligibility, and material balance constraints.

## Technology Stack

| Technology | Application |
|---|---|
| Julia | Numerical computing |
| JuMP | Mathematical optimization modeling |
| IBM CPLEX | Mixed-integer optimization |
| DataFrames.jl | Data preparation and transformation |
| CSV.jl | Data ingestion and export |
| Plots.jl | Analytical visualization |
| Jupyter Notebook | Reproducible computational analysis |
| Git | Version control |

## Data Sources

- USDA National Agricultural Statistics Service
- U.S. Census Bureau
- U.S. Energy Information Administration
- County-level geographical information
- Published techno-economic research literature

Literature-based assumptions are distinguished from regional observations. Detailed modeling assumptions and transformations are documented within the computational notebooks.

## Project Roadmap

- [x] Regional data collection and validation
- [x] Supply and demand estimation
- [x] Geographical transportation network development
- [x] Adapted multi-criteria candidate assessment
- [x] Optimization input preparation
- [ ] Mathematical model formulation
- [ ] Baseline MILP optimization
- [ ] Scenario-based uncertainty analysis
- [ ] Parameter sensitivity analysis
- [ ] Centralized versus decentralized network comparison
- [ ] Final comparative assessment

## Research Reference

Wang et al. (2024). *Regional bioethanol supply chain optimization with the integration of GIS-MCDM method and quantile-based scenario analysis.*

Journal of Environmental Management, Volume 351, 119883.

[https://doi.org/10.1016/j.jenvman.2023.119883](https://doi.org/10.1016/j.jenvman.2023.119883)

## Academic Context

Developed as an academic research project for Optimization in Chemical and Energy System Engineering.

This repository represents an independent regional adaptation and extension of the referenced research methodology. It is intended for academic and analytical purposes.

## Project Status

<<<<<<< Updated upstream
**Active development.** Computational notebooks, optimization experiments, and documentation are updated incrementally as the project progresses.
=======
**Active development.** Computational notebooks, optimization experiments, and documentation are updated incrementally as the project progresses.
>>>>>>> Stashed changes
