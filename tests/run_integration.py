"""Run isolated NeoForge dedicated-server tests. Author: Sornoski; version: 1.2.0; contact: sornoski@gmail.com."""
from pathlib import Path
import argparse
import json
import os
import shutil
import subprocess
import tomllib
import zipfile
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from build import java_path


def prepare(server, mods, jdk):
    classes = ROOT/'build/test-classes'
    classes.mkdir(exist_ok=True)
    args = (ROOT/'build/javac.args').read_text().splitlines()
    cp = args[args.index('-classpath')+1].strip('"') + ';' + java_path(ROOT/'build/classes',True)
    path = ROOT/'build/test-javac.args'
    path.write_text('\n'.join(['--release','21','-proc:none','-classpath','"'+cp+'"','-d','"'+java_path(classes,True)+'"','"'+java_path(ROOT/'tests/integration/RuntimeProbe.java',True)+'"']))
    subprocess.run([str(jdk/'javac.exe'),'@'+java_path(path,True)],check=True)
    testjar = ROOT/'build/scc-compat-test.jar'
    with zipfile.ZipFile(testjar,'w',zipfile.ZIP_DEFLATED) as archive:
        archive.writestr('META-INF/neoforge.mods.toml','modLoader="javafml"\nloaderVersion="[4,)"\nlicense="MIT"\n[[mods]]\nmodId="scc_compat_test"\nversion="1.0.0"\ndisplayName="Isolated SCC compatibility assertions"\n')
        for path in classes.rglob('*.class'):
            archive.write(path,path.relative_to(classes).as_posix())
    inventory = {}
    for path in mods.glob('*.jar'):
        with zipfile.ZipFile(path) as archive:
            if 'META-INF/neoforge.mods.toml' not in archive.namelist(): continue
            data = tomllib.loads(archive.read('META-INF/neoforge.mods.toml').decode('utf-8-sig'))
            for mod in data.get('mods',[]): inventory[mod['modId']] = (path,data)
    wanted = {'mekanism','ftbmaterials','scc','scc_machinery'}
    while True:
        expanded = set(wanted)
        for identity in wanted:
            for dependency in inventory[identity][1].get('dependencies',{}).get(identity,[]):
                if dependency.get('type')=='required' and dependency['modId'] not in {'minecraft','neoforge'}:
                    expanded.add(dependency['modId'])
        if expanded == wanted: break
        wanted = expanded
    target = server/'mods'
    target.mkdir(exist_ok=True)
    for identity in wanted: shutil.copy2(inventory[identity][0],target/inventory[identity][0].name)
    shutil.copy2(testjar,target/testjar.name)
    jar = ROOT/'dist/scc-material-compatibility-1.2.0.jar'
    shutil.copy2(jar,target/jar.name)
    (server/'config/ftbmaterials').mkdir(parents=True,exist_ok=True)
    source = mods.parent/'config/ftbmaterials/unifier-db.json'
    if source.exists(): shutil.copy2(source,server/'config/ftbmaterials/unifier-db.json')
    print('Isolated dependency set:',sorted(wanted),flush=True)


def run(server, jdk, enabled, mode=None):
    label = mode or ('enabled' if enabled else 'disabled')
    world = 'test-world-'+label
    (server/'config').mkdir(exist_ok=True)
    content = '[sawdust]\nenabled = '+str(enabled).lower()+'\n'
    (server/'config/aero_compat-server.toml').write_text(content)
    override = server/world/'serverconfig'
    override.mkdir(parents=True,exist_ok=True)
    (override/'aero_compat-server.toml').write_text(content)
    (server/'server.properties').write_text('server-ip=127.0.0.1\nserver-port=25595\nonline-mode=false\nlevel-name='+world+'\nlevel-type=minecraft:flat\ngenerate-structures=false\nview-distance=2\nsimulation-distance=2\nspawn-protection=0\nenable-query=false\nenable-rcon=false\nmax-tick-time=120000\n')
    (server/'eula.txt').write_text('eula=true\n')
    output = ROOT/'build'/('server-'+label+'.log')
    with output.open('w') as stream:
        extra = ['-Dscccompat.test.baseline=true'] if mode=='baseline' else ['-Dscccompat.test.withoutMachinery=true'] if mode=='optional-absent' else []
        result = subprocess.run([str(jdk/'java.exe'),'-Xmx3G','-Dscccompat.test.enabled='+str(enabled).lower(),*extra,'@libraries/net/neoforged/neoforge/21.1.268/win_args.txt','nogui'],cwd=str(server),stdout=stream,stderr=subprocess.STDOUT,timeout=300)
    text = output.read_text(errors='replace')
    marker = 'SCC_COMPAT_TEST SUCCESS '+('baseline' if mode=='baseline' else 'optional_absent' if mode=='optional-absent' else 'enabled='+str(enabled).lower())
    passed = marker in text and 'SCC_COMPAT_TEST FAILED' not in text
    lines = [line[:700] for line in text.splitlines() if 'SCC_COMPAT_TEST' in line or 'Caused by:' in line or 'Exception' in line][-35:]
    print(label,'exit',result.returncode,'PASS',passed,flush=True)
    print('\n'.join(lines),flush=True)
    if not passed: raise RuntimeError('Isolated '+label+' case failed; inspect '+str(output))
    return {'case':label,'enabled':enabled,'passed':passed,'checks':sum('SCC_COMPAT_TEST PASS ' in line for line in text.splitlines())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--server',type=Path,required=True)
    parser.add_argument('--mods',type=Path,required=True)
    parser.add_argument('--jdk-bin',type=Path,required=True)
    parser.add_argument('--case',choices=['enabled','disabled','both','baseline','optional-absent'],default='both')
    args = parser.parse_args()
    server = args.server.resolve()
    assert server.name == 'scc-material-test-server' and 'Temp' in server.parts
    prepare(server,args.mods,args.jdk_bin)
    moved = []
    try:
        if args.case in ['baseline','optional-absent']:
            patterns = ['scc-material-compatibility-*.jar'] if args.case=='baseline' else ['scc_machinery-*.jar']
            inactive = server/'inactive-test-mods'
            inactive.mkdir(exist_ok=True)
            for pattern in patterns:
                for path in (server/'mods').glob(pattern):
                    target = inactive/path.name
                    shutil.move(path,target)
                    moved.append((target,path))
            results = [run(server,args.jdk_bin,True,args.case)]
        else:
            results = [run(server,args.jdk_bin,value) for value in [True,False] if args.case=='both' or args.case==('enabled' if value else 'disabled')]
    finally:
        for source,target in moved: shutil.move(source,target)
    result_path = ROOT/'build/integration-results.json'
    previous = json.loads(result_path.read_text()) if result_path.exists() else []
    previous = [x for x in previous if x.get('case', 'enabled' if x['enabled'] else 'disabled') not in {r['case'] for r in results}]
    result_path.write_text(json.dumps(previous+results,indent=2))


if __name__ == '__main__': main()
