1. Extract this ZIP into your existing Bioethanol_Optimization root, so
   add_geographic_maps.py is beside both notebooks, src/geographic_maps.jl
   is in src/, and the three new files are in data/raw/.
2. Save and close both notebooks in VS Code before updating them.
3. From the project root run: python3 add_geographic_maps.py
   This appends only new cells, leaves existing cells and outputs intact,
   and creates backups in a temporary directory. It is safe to rerun.
4. Reopen both notebooks using the Julia kernel and run ONLY the appended
   "Supplementary geographical visualizations" cells, from top to bottom.
   They read your existing processed CSVs and baseline results. No solve,
   new Julia packages or environment activation is needed.
5. Save notebooks; six PNGs will be saved in results/maps/.
   Review the maps and the source note before publishing. The boundary
   data vintage is unverified; the smooth map is illustrative only.
