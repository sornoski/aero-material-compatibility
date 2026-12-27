from pathlib import Path
import zipfile,hashlib
ROOT=Path(__file__).resolve().parent
def archive(path, files):
 with zipfile.ZipFile(path,'w') as z:
  for name,data in sorted(files.items()):
   i=zipfile.ZipInfo(name,(2027,1,1,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=0o644<<16;z.writestr(i,data)
if __name__=='__main__':
 files={p.relative_to(ROOT/'resources').as_posix():p.read_bytes() for p in (ROOT/'resources').rglob('*') if p.is_file()}
 files['LICENSE']=(ROOT/'LICENSE').read_bytes()
 p=ROOT.parent/'aero-material-compatibility-1.1.0.jar'; archive(p,files);print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
