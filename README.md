# Fastest CSV Dedupe Sprint in Node

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/dankurniaone/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/dankurniaone/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty: [Fastest CSV Dedupe Sprint in Node](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

`main.py` writes the entry text, a short Node program (`main.mjs`), to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR`.

The Node program reads every `/input/<id>.in` file and writes the
matching `/output/<id>.out`. It keeps the header once, drops exact
duplicate data rows after their first appearance, and keeps the
original order. Rows are compared as whole lines, so quoted commas
need no special handling. A data row that matches the header is
still kept, since the header never enters the seen set. One trailing
empty line is ignored, CRLF input works, and every output line ends
with a newline.

One forward `indexOf` scan with no lines array, one `Set` lookup
per row, output built by string concat. The entry is 712 chars.
No dependencies beyond `node:fs`.
