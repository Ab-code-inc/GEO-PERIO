#!/usr/bin/env python3
"""Assemble the archived GEO-PERIO v1.1.0 inputs. Use run_study.py for v2."""
import argparse,json
from pathlib import Path
from download_reproducibility import assemble
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--destination",type=Path,default=Path.cwd(),help="Parent of downloads and the fresh assembled numerical project")
 p.add_argument("--offline",action="store_true")
 a=p.parse_args();base=a.destination.expanduser().resolve()
 result=assemble(Path(__file__).with_name("GEO_PERIO_v1.1.0_RELEASE_MANIFEST.json"),base/"GEO_PERIO_Downloads"/"v1.1.0",base/"GEO_PERIO_v1.1.0",a.offline)
 print(json.dumps(result,indent=2))
if __name__=="__main__":main()
