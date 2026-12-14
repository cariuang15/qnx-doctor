"""Minimal ELF header parser (pure Python, no dependencies)."""
import struct
MACHINES={0x03:"x86",0x28:"ARM",0x3E:"x86-64",0xB7:"AArch64",0xF3:"RISC-V"}
def parse_elf(data: bytes) -> dict:
    if len(data)<20 or data[:4]!=b"\x7fELF":
        return {"is_elf": False}
    cls=data[4]; endian="<" if data[5]==1 else ">"
    machine=struct.unpack(endian+"H", data[18:20])[0]
    return {"is_elf": True, "bits": 64 if cls==2 else 32,
            "endianness": "little" if data[5]==1 else "big",
            "machine": MACHINES.get(machine, hex(machine)), "machine_id": machine}
QNX_MACHINES={"AArch64","x86-64","ARM","x86"}
