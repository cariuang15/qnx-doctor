"""Health checks for a QNX SDP 8.0 project tree."""
import os
from .elf import parse_elf, QNX_MACHINES
from .buildfile import parse_buildfile, parse_makefile

def check_project(path: str) -> dict:
    findings=[]; info={"path":os.path.abspath(path)}
    def add(level,msg): findings.append({"level":level,"message":msg})
    makefile=os.path.join(path,"Makefile")
    if os.path.isfile(makefile):
        vars_=parse_makefile(open(makefile,errors="ignore").read())
        info["makefile_vars"]=vars_
        if "recurse.mk" in open(makefile,errors="ignore").read():
            add("ok","Recursive QNX Makefile (recurse.mk) found")
        else:
            add("warn","Makefile does not include recurse.mk; not a standard QNX recursive build")
    else:
        add("error","No Makefile at project root")
    common=os.path.join(path,"common.mk")
    if os.path.isfile(common):
        vars_=parse_makefile(open(common,errors="ignore").read())
        info["common_vars"]=vars_
        if vars_.get("NAME"): add("ok",f"common.mk NAME={vars_['NAME']}")
        else: add("warn","common.mk has no NAME variable")
    else:
        add("warn","No common.mk (expected for QNX recursive projects)")
    buildfiles=[]; binaries=[]
    for dirpath,_,names in os.walk(path):
        for n in names:
            p=os.path.join(dirpath,n)
            if n.endswith(".build"):
                bf=parse_buildfile(open(p,errors="ignore").read())
                buildfiles.append({"file":os.path.relpath(p,path),**bf})
                if bf["attributes"].get("virtual"):
                    add("ok",f"{n}: IFS virtual={bf['attributes']['virtual']}")
                if not bf["startup_script"]:
                    add("warn",f"{n}: no [+script] startup section")
                else:
                    add("ok",f"{n}: startup script with {len(bf['startup_script'])} line(s)")
            try:
                with open(p,"rb") as fh: head=fh.read(64)
            except OSError:
                continue
            elf=parse_elf(head)
            if elf["is_elf"]:
                binaries.append({"file":os.path.relpath(p,path),**elf})
                if elf["machine"] in QNX_MACHINES:
                    add("ok",f"{os.path.relpath(p,path)}: {elf['bits']}-bit {elf['machine']} ELF (QNX-supported target)")
                else:
                    add("warn",f"{os.path.relpath(p,path)}: ELF machine {elf['machine']} is not a QNX 8.0 target")
    info["buildfiles"]=buildfiles; info["binaries"]=binaries
    if not buildfiles: add("warn","No IFS buildfile (*.build) found")
    if not binaries: add("warn","No built ELF binaries found; build first with make")
    score=max(0,100-25*sum(1 for f in findings if f["level"]=="error")-10*sum(1 for f in findings if f["level"]=="warn"))
    return {"info":info,"findings":findings,"score":score}
