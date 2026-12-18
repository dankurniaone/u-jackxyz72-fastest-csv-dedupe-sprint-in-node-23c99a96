"""Emit the judged Node.js CSV dedupe program as entry.txt."""

import os
from pathlib import Path

ENTRY = r"""// main.mjs — CSV dedupe: header once, exact duplicate rows
// dropped, first occurrence/order kept. Whole lines compared.
import fs from'node:fs';
const dedupe=s=>{
 if(!s)return'';
 const L=s.length;let j=s.indexOf('\n');if(j<0)j=L;
 // Header hoisted, kept out of seen: equal data row survives.
 let out=s.slice(0,s[j-1]=='\r'?j-1:j)+'\n',i=j+1;
 const seen=new Set();
 // One scan; i==L drops the piece after a final newline.
 while(i<L){
  j=s.indexOf('\n',i);if(j<0)j=L;
  const row=s.slice(i,s[j-1]=='\r'?j-1:j);
  const n=seen.size;seen.add(row); // one Set op per row
  if(seen.size>n)out+=row+'\n'; // rope concat, no join pass
  i=j+1;
 }
 return out;
};
// /input/<id>.in -> /output/<id>.out
fs.mkdirSync('/output',{recursive:true});
for(const f of fs.readdirSync('/input'))if(f.endsWith('.in'))
 fs.writeFileSync('/output/'+f.slice(0,-3)+'.out',
  dedupe(fs.readFileSync('/input/'+f,'utf8')));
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
