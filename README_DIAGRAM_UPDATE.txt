Notebook Explanatory Diagram Update
===================================

Purpose
-------
This update inserts pictorial explanation cells near the top of each notebook
so that the notebooks read more like a guided research document.

Files
-----
- add_explanatory_diagrams.py  -> run this once inside the Bioethanol_Optimization folder
- README_DIAGRAM_UPDATE.txt    -> this instruction file

What it changes
---------------
- 01_Data_Preparation.ipynb    -> data logic and workflow diagrams
- 02_Optimization_Model.ipynb  -> formulation logic and decision-variable diagrams
- 03_Model_Validation.ipynb    -> validation workflow and LP relaxation diagrams
- 04_Computational_Analysis.ipynb -> sensitivity / scenario workflow diagrams
- 05_Model_Extension.ipynb     -> centralized vs decentralized comparison diagrams

What it does NOT change
-----------------------
- your existing Julia code
- your previous outputs
- your optimization results
- your markdown derivations

How to use
----------
1. Put add_explanatory_diagrams.py in the main project folder.
2. Close the notebooks if they are open.
3. Run:
       python3 add_explanatory_diagrams.py
4. Reopen the notebooks.

Notes
-----
- The script creates automatic backups in a temporary folder.
- The script is idempotent: if the diagram block is already present, it skips the notebook.
- No extra packages are required.
