import os
import sys

TEXT = r"""// Kept the first mug, binned the copies. Same here.
import f from'fs';for(const n of f.readdirSync('/input')){const t=f.readFileSync('/input/'+n,'utf8').split('\n');t.at(-1)||t.pop();f.writeFileSync('/output/'+n.slice(0,-2)+'out',[...new Set(t)].join('\n')+'\n')}"""

assert 1 <= len(TEXT) <= 280

if "MAKEFUN_OUTPUT_DIR" in os.environ:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
elif "OUTPUT_DIR" in os.environ:
    out_dir = os.environ["OUTPUT_DIR"]
else:
    out_dir = "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "wb") as handle:
    handle.write(TEXT.encode("utf-8"))
print(len(TEXT), file=sys.stderr)
