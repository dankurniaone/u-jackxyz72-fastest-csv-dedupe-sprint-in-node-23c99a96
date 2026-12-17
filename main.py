import os

TEXT = """import{readFileSync as read,writeFileSync as write,readdirSync as ls,mkdirSync as mk}from'node:fs';
// Header once; first sight wins, order kept, whole lines.
function dedupe(src,dst){
 const text=read(src,'utf8');
 if(!text)return write(dst,'');
 const lines=text.split(/\\r?\\n/);// LF or CRLF
 if(lines.at(-1)==='')lines.pop();// final newline
 if(lines.length>1&&lines.at(-1)==='')lines.pop();// trailing empty line
 // Header not in set; size grows only for a new row,
 // so one Set lookup per row decides keep or drop.
 const seen=new Set(),out=[lines[0]];
 for(let i=1;i<lines.length;i++){
  const before=seen.size;seen.add(lines[i]);
  if(seen.size>before)out.push(lines[i]);
 }
 write(dst,out.join('\\n')+'\\n');
}
const[a,b]=process.argv.slice(2);
if(a&&b)dedupe(a,b);
else{mk('/output',{recursive:true});
 for(const f of ls('/input'))
  if(f.endsWith('.in'))dedupe('/input/'+f,'/output/'+f.slice(0,-3)+'.out');}
"""


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
