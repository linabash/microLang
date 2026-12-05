grammar MicroLang;
// Parser rules: one rule per DFA state (q0..q6)
session : idle EOF ;
idle : OPEN idleOpen | TIME ready | CANCEL ;
idleOpen : CLOSE idle | TIME readyOpen | CANCEL ;
ready : OPEN readyOpen | TIME ready | START cooking | CANCEL ;
readyOpen : CLOSE ready | TIME readyOpen | CANCEL ;
cooking : OPEN pausedOpen | END | CANCEL ;
pausedOpen : CLOSE pausedClosed | CANCEL ;
pausedClosed : OPEN pausedOpen | START cooking | CANCEL ;
// Lexer rules: one token per symbol
OPEN : 'o' ;
CLOSE : 'c' ;
TIME : 't' ;
START : 's' ;
CANCEL : 'x' ;
END : 'e' ;
WS : [ \t\r\n]+ -> skip ;
UNKNOWN : . ;
