import sys
from lexer import tokenize
from parser import Parser
from interpreter import Interpreter

def main():
    with open(sys.argv[1]) as f:
        code=f.read()
    tokens=tokenize(code)
    ast=Parser(tokens).parse()
    interp=Interpreter()
    interp.exec(ast,{})
    
if __name__=="__main__":
    main()
