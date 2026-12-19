"""Emit the judged Node.js CSV dedupe program as entry.txt."""

import os
from pathlib import Path

ENTRY = r"""// Header once, first occurrence kept, exact duplicates dropped.
// Whole lines compared; one indexOf scan, no split array.
import fs from'node:fs';
fs.mkdirSync('/output',{recursive:true});
for(const f of fs.readdirSync('/input'))if(f.endsWith('.in')){
 const s=fs.readFileSync('/input/'+f,'utf8'),seen=new Set();
 let j=s.indexOf('\n');if(j<0)j=s.length;
 // Header not in seen, so an equal data row survives.
 let o=s?s.slice(0,s[j-1]=='\r'?j-1:j)+'\n':'';
 for(let i=j+1;i<s.length;i=j+1){
  j=s.indexOf('\n',i);if(j<0)j=s.length;
  const r=s.slice(i,s[j-1]=='\r'?j-1:j),z=seen.size;
  seen.add(r); // one lookup per row
  if(seen.size>z)o+=r+'\n';
 }
 fs.writeFileSync('/output/'+f.slice(0,-3)+'.out',o);
}
"""


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry must be 1-1000 chars, got {len(ENTRY)}")
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
