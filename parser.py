from ast_nodes import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self): return self.tokens[self.pos]
    def eat(self, t=None):
        tok = self.peek()
        if t and tok.type != t:
            raise RuntimeError(f"Expected {t}, got {tok}")
        self.pos += 1
        return tok

    # ===== Program =====
    def parse(self):
        return self.parse_stmt()

    # ===== Statements =====
    def parse_stmt(self):
        s = self.parse_simple()
        if self.peek().type == ";":
            self.eat(";")
            return Seq(s, self.parse_stmt())
        return s

    def parse_simple(self):
        tok = self.peek()

        if tok.type == "SKIP":
            self.eat()
            return Skip()

        if tok.type == "LOCAL":
            self.eat()
            names = self.parse_idlist()
            self.eat("IN")
            body = self.parse_stmt()
            self.eat("END")
            return Local(names, body)

        if tok.type == "IF":
            self.eat()
            c = self.parse_expr()
            self.eat("THEN")
            t = self.parse_stmt()
            self.eat("ELSE")
            e = self.parse_stmt()
            self.eat("END")
            return If(c,t,e)

        if tok.type == "PROC":
            self.eat()
            name = self.eat("ID").value
            self.eat("(")
            params = self.parse_idlist() if self.peek().type=="ID" else []
            self.eat(")")
            body = self.parse_stmt()
            self.eat("END")
            return ProcDef(name,params,body)

        if tok.type == "CASE":
            self.eat()
            e = self.parse_expr()
            self.eat("OF")
            self.eat("NIL")
            self.eat("THEN")
            s1 = self.parse_stmt()

            self.eat("[")
            self.eat("]")

            h = self.eat("ID").value
            self.eat("|")
            t = self.eat("ID").value
            self.eat("THEN")
            s2 = self.parse_stmt()
            self.eat("END")
            return Case(e, s1, h, t, s2)


        if tok.type == "PRINT":
            self.eat()
            return Print(self.parse_expr())

        # assignment or call
        name = self.eat("ID").value
        if self.peek().type == "=":
            self.eat("=")
            return Assign(name,self.parse_expr(),False)
        if self.peek().type == ":=":
            self.eat(":=")
            return Assign(name,self.parse_expr(),True)
        if self.peek().type == "(":
            self.eat("(")
            args = self.parse_exprlist() if self.peek().type!=")" else []
            self.eat(")")
            return Call(name,args)

        raise RuntimeError("Invalid statement")

    def parse_idlist(self):
        ids=[self.eat("ID").value]
        while self.peek().type==",":
            self.eat(","); ids.append(self.eat("ID").value)
        return ids

    # ===== Expressions (precedence climbing) =====
    def parse_expr(self): return self.parse_or()

    def parse_or(self):
        e=self.parse_and()
        while self.peek().type=="OR":
            self.eat(); e=BinOp("or",e,self.parse_and())
        return e

    def parse_and(self):
        e=self.parse_cmp()
        while self.peek().type=="AND":
            self.eat(); e=BinOp("and",e,self.parse_cmp())
        return e

    def parse_cmp(self):
        e=self.parse_add()
        if self.peek().type in ("==","<","<="):
            op=self.eat().type
            return BinOp(op,e,self.parse_add())
        return e

    def parse_add(self):
        e=self.parse_mul()
        while self.peek().type in ("+","-"):
            op=self.eat().type
            e=BinOp(op,e,self.parse_mul())
        return e

    def parse_mul(self):
        e=self.parse_unary()
        while self.peek().type in ("*","/"):
            op=self.eat().type
            e=BinOp(op,e,self.parse_unary())
        return e

    def parse_unary(self):
        if self.peek().type in ("NOT","-"):
            op=self.eat().type
            return UnaryOp(op,self.parse_unary())
        return self.parse_cons()

    def parse_cons(self):
        e=self.parse_atom()
        if self.peek().type=="|":
            self.eat()
            return ConsExpr(e,self.parse_cons())
        return e

    def parse_atom(self):
        tok=self.peek()
        if tok.type=="NUMBER": return IntLit(self.eat().value)
        if tok.type=="TRUE": self.eat(); return BoolLit(True)
        if tok.type=="FALSE": self.eat(); return BoolLit(False)
        if tok.type=="NIL": self.eat(); return NilLit()
        if tok.type=="ID": return Var(self.eat().value)
        if tok.type=="(":
            self.eat("("); e=self.parse_expr(); self.eat(")"); return e
        if tok.type=="[":
            self.eat("[")
            elems = self.parse_exprlist() if self.peek().type!="]" else []
            self.eat("]")
            e=NilLit()
            for x in reversed(elems):
                e=ConsExpr(x,e)
            return e
        raise RuntimeError("Invalid expression")

    def parse_exprlist(self):
        xs=[self.parse_expr()]
        while self.peek().type==",":
            self.eat(","); xs.append(self.parse_expr())
        return xs
