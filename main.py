"""Emit the judged Node.js CSV dedupe program as entry.txt."""

import os
from pathlib import Path

ENTRY = r"""// CSV dedupe, stdin -> stdout. Whole lines compared, so quoted
// commas need no parsing. First occurrence and order kept.
const fs = require('fs');
const s = fs.readFileSync(0, 'utf8');
const seen = new Set();
const out = []; // joined once at the end
let i = 0;
let head = true;
// One forward indexOf scan, no split or lines array. Ending at
// i == s.length ignores the empty piece after a final newline.
while (i < s.length) {
  let j = s.indexOf('\n', i);
  if (j < 0) j = s.length; // last row may have no newline
  let e = j;
  if (j < s.length && e > i && s[e - 1] === '\r') e--; // CR of CRLF only
  const row = s.slice(i, e);
  if (head) {
    out.push(row); // header once, unchanged, never in seen:
    head = false;      // a data row equal to it is still kept
  } else {
    const n = seen.size;
    seen.add(row); // sole Set op: size grows only when new
    if (seen.size !== n) out.push(row);
  }
  i = j + 1;
}
if (out.length) process.stdout.write(out.join('\n') + '\n');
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
