import json,zipfile,tomllib,struct
from pathlib import Path
from build import ROOT
R=ROOT/'resources'
j=ROOT.parent/'aero-material-compatibility-1.1.0.jar'
m=tomllib.loads((R/'META-INF/neoforge.mods.toml').read_text())
assert m['modLoader']=='lowcodefml' and m['mods'][0]['modId']=='aero_compat' and m['mods'][0]['version']=='1.1.0'
assert {d['modId'] for d in m['dependencies']['aero_compat']}=={'minecraft','neoforge','mekanism','ftbmaterials'}
recipe=R/'data/aero_compat/recipe'
a=json.loads((recipe/'sawdust_to_pack.json').read_text())
assert a['result']=={'id':'ftbmaterials:saw_dust','count':1}
assert a['ingredients']==[{'type':'neoforge:components','items':'mekanism:sawdust','components':{},'strict':False}]
b=json.loads((recipe/'cardboard_box_from_sawdust.json').read_text())
assert b['pattern']==['##','##'] and b['result']=={'id':'mekanism:cardboard_box','count':1}
assert b['key']['#']['children']==[{'tag':'c:dusts/wood'},a['ingredients'][0]]
for tag in (R/'data/c/tags/item/dusts').glob('*.json'):
 assert json.loads(tag.read_text())=={'replace':False,'values':['mekanism:sawdust','ftbmaterials:saw_dust']}
assert struct.unpack('>II',(R/'icon.png').read_bytes()[16:24])==(400,400)
with zipfile.ZipFile(j) as z:
 expected={p.relative_to(R).as_posix() for p in R.rglob('*') if p.is_file()}|{'LICENSE'}
 assert set(z.namelist())==expected and z.testzip() is None
print('PASS: dependencies, metadata, scope, exact recipe inputs/results, tags, icon dimensions, archive CRC and entries')
