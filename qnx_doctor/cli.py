"""qnx-doctor command line interface."""
import argparse, json, sys
from .checks import check_project
from .qemu import qemu_script
ICONS={"ok":"[OK]  ","warn":"[WARN]","error":"[ERR] "}
def main(argv=None):
    p=argparse.ArgumentParser(prog="qnx-doctor",
        description="Host tool that analyzes QNX SDP 8.0 projects: recursive Makefiles, IFS buildfiles, target ELF binaries, and QEMU launch scripts.")
    sub=p.add_subparsers(dest="cmd",required=True)
    c=sub.add_parser("check",help="Check a QNX project directory")
    c.add_argument("path"); c.add_argument("--json",action="store_true")
    q=sub.add_parser("qemu",help="Print a QEMU launch script for a QNX IFS image")
    q.add_argument("image"); q.add_argument("--arch",default="aarch64",choices=["aarch64","x86_64"])
    q.add_argument("--memory",type=int,default=512)
    a=p.parse_args(argv)
    if a.cmd=="qemu":
        print(qemu_script(a.image,a.arch,a.memory)); return 0
    report=check_project(a.path)
    if a.json:
        print(json.dumps(report,indent=2))
    else:
        print(f"QNX Doctor report for {report['info']['path']}")
        print("QNX version targeted: 8.0 (QNX Everywhere / SDP 8.0)")
        for f in report["findings"]:
            print(f"{ICONS[f['level']]} {f['message']}")
        print(f"Health score: {report['score']}/100")
    return 1 if any(f["level"]=="error" for f in report["findings"]) else 0
if __name__=="__main__":
    sys.exit(main())
