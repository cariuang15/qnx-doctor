# Devpost submission text (QNX Global Hackathon)

Project name: QNX Doctor
Tagline: A host tool that health-checks QNX 8.0 projects before they boot.
Category: Developer Tooling & Host Tools

## Inspiration
QNX projects fail late: a wrong-architecture binary, a missing startup script in
the IFS buildfile, or a non-recursive Makefile is only discovered at boot time.
QNX Doctor catches those on the host, in seconds.

## What it does
`qnx-doctor check` analyzes a QNX SDP 8.0 project tree: recursive Makefile
(recurse.mk), common.mk, IFS buildfiles (*.build: virtual attribute, file
entries, [+script] startup section), and built ELF binaries (pure-Python ELF
parser; flags non-QNX architectures). It prints findings and a 0-100 health
score, with --json for CI. `qnx-doctor qemu` generates a QEMU launch script
for a QNX IFS image (AArch64 virt or x86-64 q35).

## How we built it
Python 3 standard library only. Parsers for IFS buildfiles and QNX Makefiles,
an ELF header parser, a checks engine, and a QEMU script generator, with a
sample QNX project (samples/demo-app) and unit tests.

## QNX connection
Host-based tool supporting software targeting QNX 8.0, per the rules. Evidence:
qnx_doctor/checks.py, buildfile.py, elf.py, qemu.py; sample recursive Makefile,
common.mk and hello.build IFS buildfile. It does not itself run on QNX; it
builds/analyzes/tests QNX 8.0 software from the host.

## Build/run
QNX version 8.0; target: host (Python 3.9+), analyzed targets AArch64/x86-64
hardware or QEMU; toolchain: Python stdlib, analyzing QNX SDP 8.0 (qcc/mkifs)
projects. Commands in README.

## Challenges / accomplishments / next
Parsing IFS buildfile syntax faithfully without the SDP installed. Next:
slog2 log analysis and mkifs dry-run validation.
