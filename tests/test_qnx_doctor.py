import os, struct, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__),".."))
from qnx_doctor.elf import parse_elf
from qnx_doctor.buildfile import parse_buildfile, parse_makefile
from qnx_doctor.checks import check_project
from qnx_doctor.qemu import qemu_script

def fake_elf(machine=0xB7):
    return b"\x7fELF"+bytes([2,1,1,0])+b"\x00"*8+struct.pack("<HH",2,machine)+b"\x00"*40

def test_elf_aarch64():
    r=parse_elf(fake_elf()); assert r["is_elf"] and r["machine"]=="AArch64" and r["bits"]==64
def test_elf_reject():
    assert parse_elf(b"hello world, not elf")["is_elf"] is False
def test_buildfile():
    bf=parse_buildfile("[virtual=aarch64le,raw] boot = startup-aarch64\n[+script] ./hello &\n")
    assert bf["attributes"]["virtual"]=="aarch64le,raw"
    assert bf["startup_script"]==["./hello &"]
def test_makefile_vars():
    assert parse_makefile("NAME=hello\n")["NAME"]=="hello"
def test_check_sample():
    sample=os.path.join(os.path.dirname(__file__),"..","samples","demo-app")
    r=check_project(sample); assert r["score"]>=50
    assert any("recurse.mk" in f["message"] for f in r["findings"])
def test_qemu():
    s=qemu_script("ifs.bin","aarch64"); assert "qemu-system-aarch64" in s and "QNX 8.0" in s
