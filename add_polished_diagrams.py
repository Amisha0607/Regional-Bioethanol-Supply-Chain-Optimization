#!/usr/bin/env python3
"""Insert self-contained PNG Markdown attachments; preserve existing notebook code/outputs."""
import argparse
import base64
import copy
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import tempfile
import uuid

HERE = Path(__file__).resolve().parent
LEGACY = json.loads((HERE / 'legacy_hashes.json').read_text(encoding='utf-8'))
# Each item: figure stem, section heading pattern (None = introduction), explanatory caption.
PLAN = {
 '01_Data_Preparation.ipynb': [
  ('01_input_logic', None, 'Regional observations are transformed into the fixed parameters used by the MILP. The candidate assessment supplements this input preparation; it does not fix facility choices.')],
 '02_Optimization_Model.ipynb': [
  ('02_network', None, 'Conceptual network, not the optimized county-level solution. The same 13 counties may serve as supply zones, candidate locations and demand zones.'),
  ('02_formulation', r'^##\s*3\b.*(?:sets|parameters)', 'The objective, constraints and variable domains jointly define the MILP. Numerical scaling does not change the underlying optimization problem.'),
  ('02_variables', r'^##\s*4\b.*decision variables', 'Facility and connection decisions are discrete, whereas flows and output are continuous. The arrows describe logical dependencies; CPLEX solves all decisions jointly.'),
  ('02_objective', r'^##\s*5\b.*objective', 'The four cost components are minimized jointly. Operating and transportation costs each contain two underlying terms.'),
  ('02_constraints', r'^##\s*6\b.*constraints', 'A candidate solution is feasible only if it satisfies all modeled restrictions. Equation (6f) is handled as input preparation in Notebook 01.')],
 '03_Model_Validation.ipynb': [
  ('03_validation', None, 'The checks concern mathematical feasibility, objective consistency, optimality evidence and input quality. A review flag requires investigation; it is not an automatic pass.'),
  ('03_slack', r'^##\s*3\b.*(?:slack|binding)', 'Illustrative example. Zero slack identifies a binding constraint; negative slack outside numerical tolerance indicates a violation. Binding alone does not prove that relaxing the constraint improves cost.'),
  ('03_cost_check', r'^##\s*4\b.*objective', 'Recompute the objective using exported decisions and consistent physical units, then compare with the saved solver value and individual cost terms.'),
  ('03_relaxation', r'^##\s*5\b.*LP relaxation', 'Illustrative mixed-integer model, not Minnesota results: minimize $x+y$, subject to $0.4\\le x\\le1$, $0.8-0.5x\\le y\\le1.2$. In the MILP $x$ is binary; in its relaxation $x$ is continuous. The LP minimum is 1.0 and the MILP minimum is 1.3. The actual projected feasible-region plot, if already added, is unchanged.')],
 '04_Computational_Analysis.ipynb': [
  ('04_sensitivity', r'^##\s*3\b.*sensitivity', 'The diagram illustrates the experimental design, not measured costs. The nine joint cases permit facility choices to change and have no assigned scenario probabilities.'),
  ('04_uncertainty', r'^##\s*5\b.*uncertainty', 'Across 30 synthetic scenarios, the facility design remains fixed and operational decisions adapt. The analysis is an empirical risk screen rather than a calibrated probability forecast or exact reproduction of QSA.')],
 '05_Model_Extension.ipynb': [
  ('05_networks', None, 'Conceptual comparison of one versus multiple facilities. Fewer facilities may reduce facility costs, while more facilities may reduce transportation costs. Actual trends are determined by the optimization results.'),
  ('05_feasible_sets', r'^##\s*2\b.*mathematical extension', 'With positive demand, every feasible baseline design has at least one selected facility. Centralized and decentralized designs partition that feasible set, and the small-scale decentralized set is a subset of the decentralized set. This is a schematic, not a numerical projection; areas do not represent counts or volumes.')],
}
PREFIX = 'POLISHED-DIAGRAM-V2:'

def source(c):
    s = c.get('source', '')
    return ''.join(s) if isinstance(s, list) else s

def digest(s):
    return hashlib.sha256(s.strip().encode('utf-8')).hexdigest()

def make_cell(stem, caption):
    img = HERE / 'figures' / (stem + '.png')
    encoded = base64.b64encode(img.read_bytes()).decode('ascii')
    label = stem[3:].replace('_', ' ').capitalize()
    content = f'<!-- {PREFIX}{stem} -->\n![{label}](attachment:{img.name})\n\n*{caption}*\n'
    return {'cell_type':'markdown','id':'viz-'+uuid.uuid4().hex[:12],
            'metadata':{},'source':content.splitlines(keepends=True),
            'attachments':{img.name:{'image/png':encoded}}}

def find_anchor(cells, pattern):
    if pattern:
        for i,c in enumerate(cells):
            if c.get('cell_type')=='markdown' and re.search(pattern,source(c),re.I|re.M):
                return i+1,False
    # Keep original introduction first. If a heading was renamed, use the introduction.
    return next((i+1 for i,c in enumerate(cells) if c.get('cell_type')=='markdown'),0), bool(pattern)

def write_atomic(path, nb):
    mode=path.stat().st_mode
    fd, tmp = tempfile.mkstemp(prefix='.'+path.name+'.', dir=path.parent)
    try:
        with os.fdopen(fd,'w',encoding='utf-8') as f:
            json.dump(nb,f,ensure_ascii=False,indent=1);f.write('\n')
        os.chmod(tmp,mode & 0o777)
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=HERE,help='project folder containing the five notebooks (default: script folder)')
    p.add_argument('--dry-run',action='store_true',help='preview changes without writing notebooks')
    p.add_argument('--verify',action='store_true',help='check embedded PNG cells without changing anything')
    args=p.parse_args();root=args.root.resolve()
    missing=[n for n in PLAN if not (root/n).is_file()]
    if missing: print('Missing notebooks (will skip): '+', '.join(missing))
    if len(missing)==len(PLAN): raise SystemExit('No project notebooks found. Place the update in the project folder or use --root.')
    if args.verify:
        ok=not missing
        for name,items in PLAN.items():
            if name in missing:continue
            nb=json.loads((root/name).read_text(encoding='utf-8')); found=0
            for stem,_,_ in items:
                key=stem+'.png'; matches=[c for c in nb['cells'] if c.get('cell_type')=='markdown' and PREFIX+stem in source(c)]
                if len(matches)==1:
                    try:
                        data=base64.b64decode(matches[0]['attachments'][key]['image/png'],validate=True)
                        if data.startswith(b'\x89PNG\r\n\x1a\n') and '(attachment:'+key+')' in source(matches[0]):found+=1
                    except (KeyError,ValueError,TypeError):pass
            print(f'{name}: {found}/{len(items)} polished figures verified')
            ok &= found==len(items)
        raise SystemExit(0 if ok else 1)
    # Preflight all assets before making any changes.
    for items in PLAN.values():
        for stem,_,_ in items:
            if not (HERE/'figures'/(stem+'.png')).is_file():raise SystemExit('Missing PNG asset: '+stem)
    backup=None
    for name,items in PLAN.items():
        path=root/name
        if not path.is_file():continue
        nb=json.loads(path.read_text(encoding='utf-8'))
        original=copy.deepcopy(nb)
        # Delete only exact untouched Version 1 inserts. Modified user Markdown stays intact.
        legacy=set(LEGACY[name]);cells=[c for c in nb['cells'] if not(c.get('cell_type')=='markdown' and digest(source(c)) in legacy)]
        removed=len(nb['cells'])-len(cells);added=0
        # Insert in reverse order so multiple intro fallback figures are in the intended order.
        for stem,pattern,caption in reversed(items):
            if any(c.get('cell_type')=='markdown' and PREFIX+stem in source(c) for c in cells):continue
            idx,fallback=find_anchor(cells,pattern)
            if fallback:print(f'  {name}: heading not found for {stem}; using introduction.')
            cells.insert(idx,make_cell(stem,caption));added+=1
        nb['cells']=cells
        assert [c for c in original['cells'] if c['cell_type']=='code']==[c for c in cells if c['cell_type']=='code'], 'Code/output preservation failed'
        assert {k:v for k,v in original.items() if k!='cells'}=={k:v for k,v in nb.items() if k!='cells'}, 'Notebook metadata changed'
        if removed or added:
            if not args.dry_run:
                if backup is None:backup=Path(tempfile.mkdtemp(prefix='bioethanol_polished_backup_'))
                shutil.copy2(path,backup/name)
                write_atomic(path,nb)
            print(f'{name}: {"would remove" if args.dry_run else "removed"} {removed} unchanged V1 cells; {"would add" if args.dry_run else "added"} {added} PNG figures; code/outputs preserved.')
        else:print(f'{name}: already updated; unchanged.')
    if backup:print('Original notebook backups: '+str(backup))
    if args.dry_run:print('Dry run only; no files modified.')

if __name__=='__main__':main()
