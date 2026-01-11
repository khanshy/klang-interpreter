import re

KEYWORDS = {
    "local","in","end","if","then","else","proc","case","of",
    "nil","true","false","skip","and","or","not","print"
}

TOKEN_SPEC = [
    ("NUMBER", r"\d+"),
    ("ID", r"[A-Za-z_][A-Za-z0-9_]*"),
    ("OP", r":=|==|<=|=|\+|-|\*|/|<|\|"),
    ("SYMBOL", r"[(),;\[\]]"),
    ("SKIP", r"[ \t\n]+"),
    ("MISMATCH", r"."),
]

class Token:
    def __init__(self, typ, val):
        self.type = typ
        self.value = val
    def __repr__(self):
        return f"{self.type}:{self.value}"

def tokenize(code):
    regex = "|".join(f"(?P<{n}>{r})" for n,r in TOKEN_SPEC)
    tokens = []
    for m in re.finditer(regex, code):
        kind = m.lastgroup
        value = m.group()
        if kind == "NUMBER":
            tokens.append(Token("NUMBER", int(value)))
        elif kind == "ID":
            if value in KEYWORDS:
                tokens.append(Token(value.upper(), value))
            else:
                tokens.append(Token("ID", value))
        elif kind == "OP" or kind == "SYMBOL":
            tokens.append(Token(value, value))
        elif kind == "SKIP":
            continue
        else:
            raise RuntimeError(f"Unexpected character {value}")
    tokens.append(Token("EOF", None))
    return tokens
