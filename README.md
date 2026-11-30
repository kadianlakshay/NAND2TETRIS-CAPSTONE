# Capstone: Make the Computer Draw a Box

**Personal number used:** K = 24  
**K mod 3 = 0:** the assembler writes all predefined symbols, labels and allocated variables to `symbols.txt`.

## Box dimensions

- Top row: 24
- Height: 20 rows
- Width: 16 pixels (one 16-bit screen word)
- Screen address of top-left word: `SCREEN + 32 * 24 = 16384 + 768 = 17152`

## Requirements

- Python 3.8 or later (assembler)
- Official Nand2Tetris tools (CPU Emulator and Hardware Simulator)
- Java for the desktop Nand2Tetris tools

Official software: https://www.nand2tetris.org/software  
Online IDE: https://nand2tetris.github.io/web-ide/

## Assemble Box.asm

Open a terminal in this folder and run:

```bash
python assembler.py Box.asm
```

This creates `Box.hack` and `symbols.txt`.

## Run in CPU Emulator

1. Open the official CPU Emulator.
2. Choose **File > Load Program** (or the equivalent Load button).
3. Select `Box.hack`.
4. Start/Run the program.
5. Enable keyboard input in the emulator, then press and release a key.
6. The rectangle is at row 24, at the left edge, and is 20 rows high by 16 pixels wide.

The program checks the keyboard continuously. It writes `-1` to one screen word per row while a key is down and writes `0` to those words when no key is down.

## HDL notes

`CPU.hdl`, `Memory.hdl`, and `Computer.hdl` are the Project 5 integration chips. They depend on the standard Project 1–3 chips and built-in Hack chips supplied by the official Hardware Simulator. Keep your completed earlier lab chips in the same project directory or use the simulator's built-in versions where permitted.

**Important:** Run the official `CPU.tst`, `Memory.tst`, `ComputerAdd.tst`, `ComputerMax.tst`, and `ComputerRect.tst` in the Hardware Simulator and capture your own screenshots. This ZIP does not include fabricated test screenshots or claim those tests have been run.

## Viva preparation

- `SCREEN` is RAM address 16384.
- Each screen row has 32 words; each word represents 16 horizontal pixels.
- `R0` stores the address of the current row's screen word.
- `R1` counts the 20 rows.
- `KBD` is memory-mapped at address 24576.
- `D;JNE` branches to drawing when the keyboard register is nonzero.
