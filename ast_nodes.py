from dataclasses import dataclass
from typing import List, Optional

# ===== Expressions =====
class Expr: pass

@dataclass
class IntLit(Expr):
    value: int

@dataclass
class BoolLit(Expr):
    value: bool

@dataclass
class NilLit(Expr):
    pass

@dataclass
class Var(Expr):
    name: str

@dataclass
class BinOp(Expr):
    op: str
    left: Expr
    right: Expr

@dataclass
class UnaryOp(Expr):
    op: str
    expr: Expr

@dataclass
class ConsExpr(Expr):
    head: Expr
    tail: Expr


# ===== Statements =====
class Stmt: pass

@dataclass
class Skip(Stmt): pass

@dataclass
class Seq(Stmt):
    first: Stmt
    second: Stmt

@dataclass
class Local(Stmt):
    names: List[str]
    body: Stmt

@dataclass
class Assign(Stmt):
    name: str
    expr: Expr
    mutable: bool

@dataclass
class If(Stmt):
    cond: Expr
    then_branch: Stmt
    else_branch: Stmt

@dataclass
class ProcDef(Stmt):
    name: str
    params: List[str]
    body: Stmt

@dataclass
class Call(Stmt):
    name: str
    args: List[Expr]

@dataclass
class Case(Stmt):
    expr: Expr
    nil_branch: Stmt
    head: str
    tail: str
    cons_branch: Stmt

@dataclass
class Print(Stmt):
    expr: Expr
