import os

# The judged artifact: a lean Node program (main.mjs) that deduplicates CSV
# rows in one pass. Kept verbatim so entry.txt is exactly the program judged.
PROGRAM = r"""import{readdirSync,readFileSync,writeFileSync}from'node:fs';
// One O(n) pass: whole-line Set, no CSV parsing, one write.
for(const f of readdirSync('/input').filter(f=>f.endsWith('.in'))){
  const lines=readFileSync('/input/'+f,'utf8').split(/\r?\n/);
  if(lines.at(-1)==='')lines.pop(); // ignore trailing empty line
  const seen=new Set(),out=lines.slice(0,1);
  for(let i=1;i<lines.length;i++)
    if(seen.size<seen.add(lines[i]).size)out.push(lines[i]);
  writeFileSync('/output/'+f.slice(0,-3)+'.out',out.length?out.join('\n')+'\n':'');
}
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(PROGRAM)
os.chmod(path, 0o644)
