#!/usr/bin/env python3
"""Two-pass Hack assembler for the Nand2Tetris Hack ISA.
Usage: python assembler.py Box.asm
Writes Box.hack and symbols.txt beside the source file.
"""
from pathlib import Path
import re
import sys

DEST = {
    "": "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111"
}
JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"
}
COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001", "!M": "1110001",
    "-D": "0001111", "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101",
}

def predefined_symbols():
    s = {f"R{i}": i for i in range(16)}
    s.update({
        "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
        "SCREEN": 16384, "KBD": 24576,
    })
    for i in range(16):
        s[f"5CREEN{i}"] = 16384 + i  # harmless named aliases; not used by Box.asm
    return s

def clean_source(path):
    result = []
    for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.split("//", 1)[0].strip()
        if line:
            result.append((line_no, re.sub(r"\s+", "", line)))
    return result

def assemble(source_path):
    source = clean_source(source_path)
    symbols = predefined_symbols()
    instructions = []
    rom_address = 0
    duplicate_labels = []

    # Pass 1: labels
    for line_no, line in source:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]
            if not label or not re.fullmatch(r"[A-Za-z_.$:][\w.$:]*", label):
                raise ValueError(f"Line {line_no}: invalid label declaration")
            if label in symbols:
                duplicate_labels.append((line_no, label))
            else:
                symbols[label] = rom_address
        else:
            instructions.append((line_no, line))
            rom_address += 1

    # Required K=24 feature: persist labels and variables in symbols.txt.
    # Pass 2: encode instructions and allocate variables from RAM[16].
    next_variable = 16
    machine = []
    for line_no, line in instructions:
        try:
            if line.startswith("@"):
                value = line[1:]
                if value.isdigit():
                    number = int(value)
                else:
                    if not re.fullmatch(r"[A-Za-z_.$:][\w.$:]*", value):
                        raise ValueError("invalid A-instruction symbol")
                    if value not in symbols:
                        symbols[value] = next_variable
                        next_variable += 1
                    number = symbols[value]
                if not 0 <= number <= 32767:
                    raise ValueError("A-instruction value must be 0..32767")
                machine.append(f"{number:016b}")
            else:
                if line.count("=") > 1 or line.count(";") > 1:
                    raise ValueError("invalid C-instruction")
                if ";" in line:
                    left, jump = line.split(";", 1)
                    if jump not in JUMP:
                        raise ValueError("invalid jump mnemonic")
                else:
                    left, jump = line, ""
                if "=" in left:
                    dest, comp = left.split("=", 1)
                    if dest not in DEST:
                        raise ValueError("invalid destination mnemonic")
                else:
                    dest, comp = "", left
                if comp not in COMP:
                    raise ValueError("invalid computation mnemonic")
                machine.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])
        except ValueError as exc:
            raise ValueError(f"Line {line_no}: {exc}") from None

    out_path = source_path.with_suffix(".hack")
    out_path.write_text("\n".join(machine) + "\n", encoding="utf-8")
    symbol_path = source_path.with_name("symbols.txt")
    symbol_lines = [f"{name} = {address}" for name, address in symbols.items()]
    symbol_path.write_text("\n".join(symbol_lines) + "\n", encoding="utf-8")

    for line_no, label in duplicate_labels:
        print(f"Warning: Line {line_no}: duplicate label '{label}' (first definition kept)")
    print(f"Created {out_path.name} ({len(machine)} instructions)")
    print(f"Created {symbol_path.name}")
    return out_path

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python assembler.py <file.asm>")
        sys.exit(1)
    try:
        assemble(Path(sys.argv[1]))
    except (OSError, ValueError) as error:
        print(error)
        sys.exit(1)
