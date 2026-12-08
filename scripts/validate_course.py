from pathlib import Path
import re
import sys
from decimal import Decimal
import yaml

root = Path(__file__).resolve().parents[1]
errors = []
def require(ok, message):
    if not ok:
        errors.append(message)

for n in ('01', '02', '03', '04', '05', '06', '07', '08'):
    require((root / f'aula-{n}/README.md').is_file(), f'Aula {n} ausente')
readme = (root / 'README.md').read_text()
hours = re.findall(r'^\| \[\d{2}\].*?\| (\d+) \|', readme, re.M)
require(len(hours) == 8 and sum(map(int,hours)) == 30, 'Trilha não totaliza 30h')
rubric = (root / 'RUBRICA.md').read_text()
points = re.findall(r'^\| (?:M[1-8]|DOC) \|.*?\| (\d+,\d+) \|', rubric, re.M)
require(len(points) == 9 and sum(Decimal(p.replace(',', '.')) for p in points) == 10, 'Rubrica não totaliza 10')
for f in root.rglob('*.md'):
    if '.git' in f.parts: continue
    for link in re.findall(r'\[[^\]]+\]\(([^)]+)\)', f.read_text()):
        if '://' in link or link.startswith('#'): continue
        require((f.parent / link.split('#')[0]).exists(), f'Link quebrado: {f.relative_to(root)} -> {link}')
labs = list((root / 'girus/labs').glob('*/lab.yaml'))
require(len(labs) == 4, 'Quantidade de labs próprios diferente de quatro')
for path in labs:
    try:
        outer = yaml.safe_load(path.read_text())
        inner = yaml.safe_load(outer['data']['lab.yaml'])
        require(outer['kind'] == 'ConfigMap' and outer['metadata']['namespace'] == 'girus', str(path))
        require(outer['metadata']['labels']['app'] == 'girus-lab-template', str(path))
        require(inner['name'] == path.parent.name and inner['tasks'], str(path))
        for task in inner['tasks']:
            require(bool(task['steps']) and bool(task['validation']), f'Tarefa incompleta: {path}')
            for check in task['validation']:
                require(all(check.get(k) for k in ('command','expectedOutput','errorMessage')), str(path))
    except (ValueError, KeyError, TypeError, yaml.YAMLError) as ex:
        errors.append(f'{path}: {ex}')
for p in ('Dockerfile', 'compose.yaml', '.github/workflows/ci.yml', '.github/workflows/deploy.yml', 'infra/main.tf'):
    require(not (root / 'starter' / p).exists(), f'Gabarito indevido: {p}')
require((root / 'starter/package-lock.json').is_file(), 'Lockfile ausente')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print(f'OK: 8 aulas/30h, rubrica 10, links locais, {len(labs)} ConfigMaps, starter sem gabarito.')
