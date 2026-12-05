import sys
from antlr4 import FileStream, CommonTokenStream, Token
from MicroLangLexer import MicroLangLexer

try:
    stream = FileStream("input.txt", encoding="utf-8") 
except FileNotFoundError:
    print("File not found. Please make sure file exists in the current directory.")
    sys.exit(1)

def run_parser(tokens):
    #placeholder for parser function
    print("parser notconnected yet")

 
lexer = MicroLangLexer(stream)                       # sticker-maker
tokens = CommonTokenStream(lexer)                    # box
tokens.fill()                                        # put every sticker in the box

has_unknown = False
count = 0
for tok in tokens.tokens:
    if tok.type != Token.EOF:  
        count+=1
        if tok.type == MicroLangLexer.UNKNOWN:
            print("Unknown token", tok.text, "in position", tok.tokenIndex+1)
            has_unknown = True
        else:
            print(tok.text, lexer.symbolicNames[tok.type])
    

if count == 0:
    print("No tokens found in the input file.")
if has_unknown:
    print("Input file rejected due to unknown tokens.")
else: 
    run_parser(tokens)