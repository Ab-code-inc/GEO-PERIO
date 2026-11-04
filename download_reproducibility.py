#!/usr/bin/env python3
"""Assemble checksum-pinned scientific inputs from explicit release members."""
import argparse,hashlib,json,os,shutil,stat,urllib.request,zipfile
from pathlib import Path,PurePosixPath
def checksum(p):
 h=hashlib.sha256()
 with p.open("rb") as f:
  for b in iter(lambda:f.read(4*1024*1024),b""):h.update(b)
 return h.hexdigest()
def safe_relative(name):
 p=PurePosixPath(name)
 if p.is_absolute() or not p.parts or any(x in ("..",".","") for x in p.parts) or "\\" in name:
  raise ValueError("Unsafe release-relative path: "+name)
 return p
def assemble(manifest,asset_dir,output,offline=False):
 m=json.loads(manifest.read_text())
 if m.get("schema")!="GEO_PERIO_SCIENTIFIC_RELEASE_ASSEMBLY_V1":raise ValueError("Unsupported release manifest")
 if output.exists() and any(output.iterdir()):raise ValueError("Choose an empty output directory")
 output.mkdir(parents=True,exist_ok=True);asset_dir.mkdir(parents=True,exist_ok=True)
 seen=set()
 for asset in m["assets"]:
  name=asset["name"];safe_relative(name)
  if "/" in name:raise ValueError("Asset name must be a basename")
  archive=asset_dir/name
  if not archive.exists():
   if offline:raise FileNotFoundError(archive)
   partial=asset_dir/(name+".partial")
   with urllib.request.urlopen(asset["url"]) as r,partial.open("wb") as w:shutil.copyfileobj(r,w,4*1024*1024)
   if partial.stat().st_size!=asset["bytes"] or checksum(partial)!=asset["sha256"]:
    raise ValueError("Downloaded asset checksum mismatch: "+name)
   os.replace(partial,archive)
  if archive.stat().st_size!=asset["bytes"] or checksum(archive)!=asset["sha256"]:
   raise ValueError("Asset checksum mismatch: "+name)
  with zipfile.ZipFile(archive) as z:
   for entry in asset["members"]:
    rel=safe_relative(entry["path"]);member=entry["member"];safe_relative(member)
    if str(rel) in seen:raise ValueError("Duplicate release destination: "+str(rel))
    seen.add(str(rel));info=z.getinfo(member)
    if stat.S_ISLNK(info.external_attr>>16) or info.is_dir():raise ValueError("Non-file archive entry")
    dest=output/str(rel);dest.parent.mkdir(parents=True,exist_ok=True)
    h=hashlib.sha256();size=0
    with z.open(info) as r,dest.open("xb") as w:
     for b in iter(lambda:r.read(4*1024*1024),b""):h.update(b);size+=len(b);w.write(b)
    if size!=entry["bytes"] or h.hexdigest()!=entry["sha256"]:
     raise ValueError("Extracted input checksum mismatch: "+str(rel))
    os.chmod(dest,0o755 if entry.get("executable") else 0o644)
 mp=output/"PUBLIC_CONTENT_MANIFEST.json"
 if checksum(mp)!=m["content_manifest_sha256"]:raise ValueError("Assembled content manifest mismatch")
 import runpy,sys
 prior=sys.argv;sys.argv=["verify_public_release.py","--root",str(output)]
 try:runpy.run_path(str(output/"code/py/verify_public_release.py"),run_name="__main__")
 finally:sys.argv=prior
 return {"release":m["release"],"files_extracted":len(seen),"package_integrity_verified":True,
         "independent_source_approval_claimed":False,"models_executed":False,"external_reference_state":"SEPARATE_PINNED_UPSTREAM_ACQUISITION_REQUIRED"}
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--manifest",type=Path,required=True)
 p.add_argument("--asset-dir",type=Path,required=True)
 p.add_argument("--output",type=Path,required=True)
 p.add_argument("--offline",action="store_true")
 a=p.parse_args();print(json.dumps(assemble(a.manifest,a.asset_dir,a.output,a.offline),indent=2))
if __name__=="__main__":main()
