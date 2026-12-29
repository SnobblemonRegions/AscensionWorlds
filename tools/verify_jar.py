"""Checks the built jar: it plugs into AscensionLib, needs no other feature mod, and has no file that AscensionLib's jar has too. Usage: verify_jar.py [<maven folder>]"""
import json, pathlib, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
MODS = {'ascensionworlds', 'ascensionarena', 'ascensioncharters'}
props = dict(l.split('=', 1) for l in (ROOT / 'gradle.properties').read_text().splitlines() if '=' in l and not l.startswith('#'))
lib = props['ascensionlib_version'].strip()
maven = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / 'maven'
library = set(zipfile.ZipFile(maven / f'com/cobbleascend/ascensionlib/{lib}/ascensionlib-{lib}.jar').namelist())
jars = [p for p in (ROOT / 'build/libs').glob(f"*-{props['mod_version'].strip()}.jar")]
assert len(jars) == 1, jars
with zipfile.ZipFile(jars[0]) as z:
    names = {n for n in z.namelist() if not n.endswith('/')}
    about = json.loads(z.read('fabric.mod.json'))
assert about['id'] in MODS and about['depends']['ascensionlib'] == '>=' + lib, about['depends']
assert not MODS & set(about['depends']), 'a feature mod never needs another one'
for entry in about['entrypoints']['ascensionlib']:
    assert entry.replace('.', '/') + '.class' in names, entry
for config in about.get('mixins', []):
    assert config in names, config
twice = {n for n in names & library if not n.startswith('META-INF/') and n != 'fabric.mod.json'}
assert not twice, f'also in AscensionLib: {sorted(twice)[:5]}'
print(jars[0].name, 'OK:', len(names), 'files')
