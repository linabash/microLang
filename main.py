import sys
from antlr4 import FileStream, CommonTokenStream, Token
from MicroLangLexer import MicroLangLexer
from syntax_analyzer import run_parser 

try:
    stream = FileStream("input.txt", encoding="utf-8") 
except FileNotFoundError:
    print("File not found. Please make sure file exists in the current directory.")
    sys.exit(1)


 
lexer = MicroLangLexer(stream)                       
tokens = CommonTokenStream(lexer)                    
tokens.fill()                                        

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