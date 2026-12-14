"""Parser for QNX IFS buildfiles (.build) and recursive Makefiles."""
import re
def parse_buildfile(text: str) -> dict:
    attrs={}; files=[]; script=[]
    in_script=False
    for raw in text.splitlines():
        line=raw.strip()
        if not line or line.startswith("#"): continue
        if line.startswith("[") and "]" in line and "=" in line.split("]")[0]:
            inside=line[1:line.index("]")]
            for part in inside.split():
                if "=" in part:
                    k,v=part.split("=",1); attrs[k]=v
            rest=line[line.index("]")+1:].strip()
            if not rest: continue
            line=rest
        if line.startswith("[+script]"):
            in_script=True
            rest=line[len("[+script]"):].strip()
            if rest: script.append(rest)
            continue
        if in_script:
            script.append(line); continue
        m=re.match(r"(?:\[.*\]\s*)?(\S+)(?:\s*=\s*(\S+))?", line)
        if m: files.append({"target":m.group(1),"source":m.group(2) or m.group(1)})
    return {"attributes":attrs,"files":files,"startup_script":script}
def parse_makefile(text: str) -> dict:
    vars_={}
    for raw in text.splitlines():
        m=re.match(r"^([A-Z_][A-Z0-9_]*)\s*[?+]?=\s*(.+)$", raw.strip())
        if m: vars_[m.group(1)]=m.group(2).strip()
    return vars_
