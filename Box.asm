// Capstone: Make the Computer Draw a Box
// Personal number K = 24
// Box: top row 24, height 20 rows, width 16 pixels (one screen word).
// While a key is pressed draw black; when released clear the same area.

(LOOP)
    @KBD
    D=M
    @DRAW
    D;JNE
    @CLEAR
    0;JMP

(DRAW)
    @SCREEN
    D=A
    @768
    D=D+A
    @R0
    M=D
    @20
    D=A
    @R1
    M=D

(DRAW_ROW)
    @R0
    A=M
    M=-1
    @32
    D=A
    @R0
    M=D+M
    @R1
    MD=M-1
    @DRAW_ROW
    D;JGT
    @LOOP
    0;JMP

(CLEAR)
    @SCREEN
    D=A
    @768
    D=D+A
    @R0
    M=D
    @20
    D=A
    @R1
    M=D

(CLEAR_ROW)
    @R0
    A=M
    M=0
    @32
    D=A
    @R0
    M=D+M
    @R1
    MD=M-1
    @CLEAR_ROW
    D;JGT
    @LOOP
    0;JMP
