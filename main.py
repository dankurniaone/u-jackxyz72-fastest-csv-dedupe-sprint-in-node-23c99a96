"""Emit the judged Node.js CSV dedupe program as entry.txt."""

import os
from pathlib import Path

ENTRY = r"""// main.mjs — CSV dedupe: header once unchanged, exact duplicate
// rows dropped, first occurrence and order kept. Whole lines
// compared, so quoted commas need no parsing.
import fs from'node:fs';
const dedupe=s=>{
 const seen=new Set(),out=[];let i=0,head=true;
 // One scan, no lines array; stopping at i==s.length drops the
 // empty piece after a final newline.
 while(i<s.length){
  let j=s.indexOf('\n',i);if(j<0)j=s.length;
  const row=s.slice(i,s[j-1]=='\r'?j-1:j); // CRLF: drop CR
  if(head){out.push(row);head=false} // header stays out of seen,
  else{const n=seen.size;seen.add(row); // so a data row equal to
   if(seen.size>n)out.push(row)} // it survives; one Set op/row
  i=j+1;
 }
 return out.length?out.join('\n')+'\n':'';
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
