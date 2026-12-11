POLISHED NOTEBOOK FIGURES — VERSION 2

1. Extract all contents of this ZIP into your Bioethanol_Optimization project
   folder, keeping figures/ and legacy_hashes.json next to the Python script.
2. Save and close all five notebooks before editing them with the script.
3. From the project root, run:
       python3 add_polished_diagrams.py --dry-run
       python3 add_polished_diagrams.py
       python3 add_polished_diagrams.py --verify
4. Reopen the notebooks and scroll to the relevant sections.

Expected new figure counts: 01:1, 02:5, 03:4, 04:2, 05:2 (14 total).
The script uses only the Python standard library. No Julia code is executed.
The figures are standard Jupyter Markdown PNG attachments, stored directly
inside the notebook JSON. No additional runtime dependencies or relative
image links are needed. Jupyter/VS Code should display them; GitHub rendering
may vary. The supplied PNG files are also available separately in figures/.

The script removes only exact unchanged Markdown cells from the old diagram
update, retaining any cells you edited. It skips already-added V2 figures.
If a section heading is different in your local notebook, the corresponding
figure is inserted near the introduction instead, and the script prints a note.
Code cells, their metadata and execution outputs are checked for exact equality
before writing. Notebook metadata is preserved; original notebook copies are
saved in the temporary backup directory printed by the script.

Nothing here reruns optimization or changes the geographical inputs, results,
existing plots, custom feasible-region cells, or the stacked bar correction.
All added figures are conceptual, not additional numerical results.

After reviewing, commit your updated notebooks. You can also commit this script,
legacy_hashes.json and the figures/ assets if you want the update reproducible.
