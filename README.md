# QNX Doctor

A host-based developer tool for **QNX 8.0 (QNX Everywhere / SDP 8.0)** projects.
It runs on your Linux/macOS/Windows host and analyzes software that targets QNX 8.0,
so problems are caught before you boot an image on hardware or QEMU.

Category: **Developer Tooling & Host Tools** (QNX Global Hackathon).

## What it does

- `qnx-doctor check <project>` — health-checks a QNX SDP project tree:
  - recursive `Makefile` (`recurse.mk`) and `common.mk` (`NAME`, sources)
  - IFS buildfiles (`*.build`): parses `[virtual=...]` attributes, file entries,
    and the `[+script]` startup section
  - built binaries: pure-Python ELF parser reports bitness and machine
    (AArch64 / x86-64 / ARM / x86 are QNX 8.0 targets; anything else is flagged)
  - prints a 0-100 health score, or `--json` for CI
- `qnx-doctor qemu <ifs-image> --arch aarch64|x86_64` — prints a ready-to-run
  QEMU launch script for a QNX IFS image (machine, CPU, memory, serial console).

## QNX connection (evidence)

This is a host tool, not an on-target app. Its entire output is QNX-specific:
it understands QNX recursive Makefiles, `common.mk`, IFS buildfile syntax
(`mkifs`), QNX target architectures, and QEMU targets used with QNX 8.0 images.
Relevant code: `qnx_doctor/checks.py`, `qnx_doctor/buildfile.py`,
`qnx_doctor/elf.py`, `qnx_doctor/qemu.py`. Sample QNX project: `samples/demo-app/`
(recursive Makefile, common.mk, main.c, hello.build IFS buildfile).

## Build and run instructions

- **QNX version**: 8.0 (QNX Everywhere, SDP 8.0) — the version this tool targets
- **Target**: host tool (Linux/macOS/Windows, Python 3.9+); analyzed targets are
  QNX 8.0 on AArch64 / x86-64, hardware or QEMU
- **Toolchain**: Python 3.9+ standard library only for the tool itself;
  QNX SDP 8.0 (`qcc`, `mkifs`) is the toolchain whose projects it analyzes

```sh
git clone https://github.com/cariuang15/qnx-doctor.git
cd qnx-doctor
python3 -m qnx_doctor check samples/demo-app
python3 -m qnx_doctor check samples/demo-app --json
python3 -m qnx_doctor qemu ifs.bin --arch aarch64 > run-qemu.sh
python3 -m pytest tests/ -q   # or: python3 -m unittest discover tests
```

No third-party dependencies.

## License

MIT (see LICENSE).
