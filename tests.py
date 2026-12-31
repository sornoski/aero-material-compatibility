"""Validate published resources and artifact boundaries. Author: Sornoski; version: 1.2.0; contact: sornoski@gmail.com."""
import json
import struct
import tomllib
import zipfile
from build import ROOT, VERSION

resources = ROOT/'resources'
metadata = tomllib.loads((resources/'META-INF/neoforge.mods.toml').read_text())
assert metadata['modLoader']=='javafml'
assert metadata['mods'][0]['modId']=='aero_compat'
assert metadata['mods'][0]['version']==VERSION
assert 'SCC' in metadata['mods'][0]['displayName']
assert 'Super Cool Calculator' in metadata['mods'][0]['description']
dependencies = {d['modId']:d for d in metadata['dependencies']['aero_compat']}
assert set(dependencies)=={'minecraft','neoforge','mekanism','ftbmaterials','scc_machinery'}
assert dependencies['scc_machinery']['type']=='optional'
recipes = resources/'data/aero_compat/recipe'
conversion = json.loads((recipes/'sawdust_to_pack.json').read_text())
assert conversion['result']=={'id':'ftbmaterials:saw_dust','count':1}
assert conversion['ingredients']==[{'type':'neoforge:components','items':'mekanism:sawdust','components':{},'strict':False}]
cardboard = json.loads((recipes/'cardboard_box_from_sawdust.json').read_text())
assert cardboard['pattern']==['##','##'] and cardboard['result']=={'id':'mekanism:cardboard_box','count':1}
assert cardboard['key']['#']['children']==[{'tag':'c:dusts/wood'},conversion['ingredients'][0]]
assert all(recipe['neoforge:conditions']==[{'type':'aero_compat:sawdust_enabled'}] for recipe in [conversion,cardboard])
for path in (resources/'data/c/tags/item/dusts').glob('*.json'):
    assert json.loads(path.read_text())=={'replace':False,'values':['mekanism:sawdust','ftbmaterials:saw_dust']}
assert struct.unpack('>II',(resources/'icon.png').read_bytes()[16:24])==(400,400)
assert tomllib.loads((ROOT/'defaultconfigs/aero_compat-server.toml').read_text())['sawdust']['enabled'] is True
with zipfile.ZipFile(ROOT/'dist'/('scc-material-compatibility-'+VERSION+'.jar')) as archive:
    expected = {p.relative_to(resources).as_posix() for p in resources.rglob('*') if p.is_file()}|{'LICENSE'}
    classes = [n for n in archive.namelist() if n.endswith('.class')]
    assert set(archive.namelist()) == expected|set(classes)
    assert len(classes)==6 and all(n.startswith('dev/sornoski/scccompat/') for n in classes)
    assert not any('test/' in n for n in classes)
    assert archive.testzip() is None
print('PASS: metadata, backward-compatible ID, scoped dependencies, conditional recipes, additive tags, default enabled policy, archive CRC and production-only class scope')
