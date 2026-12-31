"""Build SCC Material Compatibility. Author: Sornoski; version: 1.2.0; contact: sornoski@gmail.com."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parent
VERSION = '1.2.0'


def java_path(path, windows_java):
    value = str(path.resolve())
    if windows_java and os.name != 'nt':
        value = subprocess.check_output(['wslpath','-w',value],text=True).strip()
    return value.replace('\\','/')


def build(jdk, libraries, mods):
    javac = jdk / ('javac.exe' if (jdk/'javac.exe').exists() else 'javac')
    windows_java = javac.suffix == '.exe'
    classes = ROOT/'build/classes'
    classes.mkdir(parents=True,exist_ok=True)
    jars = []
    version = 'neoforge-21.1.268'
    while version:
        metadata = libraries.parent/'versions'/version/(version+'.json')
        data = json.loads(metadata.read_text())
        for item in data.get('libraries',[]):
            path = item.get('downloads',{}).get('artifact',{}).get('path')
            if path and (libraries/path).exists():
                jars.append(libraries/path)
        version = data.get('inheritsFrom')
    jars.extend((libraries/'net/neoforged/neoforge/21.1.268').glob('*-client.jar'))
    jars.extend((libraries/'net/neoforged/neoforge/21.1.268').glob('*-universal.jar'))
    jars.extend((libraries/'net/minecraft/client/1.21.1-20240808.144430').glob('*-srg.jar'))
    jars.extend(mods.glob('*.jar'))
    separator = ';' if windows_java else os.pathsep
    quoted = lambda p:'"'+java_path(p,windows_java)+'"'
    args = ROOT/'build/javac.args'
    args.write_text('\n'.join(['--release','21','-proc:none','-encoding','UTF-8','-classpath',
        '"'+separator.join(java_path(p,windows_java) for p in jars)+'"','-d',quoted(classes)] +
        [quoted(p) for p in sorted((ROOT/'src/main/java').rglob('*.java'))]))
    subprocess.run([str(javac),'@'+java_path(args,windows_java)],check=True)
    files = {p.relative_to(ROOT/'resources').as_posix():p.read_bytes() for p in (ROOT/'resources').rglob('*') if p.is_file()}
    files.update({p.relative_to(classes).as_posix():p.read_bytes() for p in classes.rglob('*.class')})
    files['LICENSE'] = (ROOT/'LICENSE').read_bytes()
    target = ROOT/'dist'/('scc-material-compatibility-'+VERSION+'.jar')
    target.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(target,'w') as archive:
        for name,data in sorted(files.items()):
            info = zipfile.ZipInfo(name,(2027,1,1,0,0,0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info,data)
    print(target.name,hashlib.sha256(target.read_bytes()).hexdigest())
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jdk-bin',type=Path,required=True)
    parser.add_argument('--libraries',type=Path,required=True)
    parser.add_argument('--mods',type=Path,required=True)
    args = parser.parse_args()
    build(args.jdk_bin,args.libraries,args.mods)


if __name__ == '__main__':
    main()
