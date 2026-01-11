from ast_nodes import *

class Closure:
    def __init__(self, params, body, env):
        self.params = params
        self.body = body
        self.env = env


class Interpreter:
    def __init__(self):
        self.store = {}
        self.next_loc = 0

    def fresh(self):
        l = self.next_loc
        self.next_loc += 1
        return l

    def eval_expr(self, e, env):
        if isinstance(e, IntLit):
            return e.value
        if isinstance(e, BoolLit):
            return e.value
        if isinstance(e, NilLit):
            return None
        if isinstance(e, Var):
            l = env[e.name]
            v = self.store[l]
            if v == "unbound":
                raise RuntimeError("unbound variable")
            return v
        if isinstance(e, UnaryOp):
            v = self.eval_expr(e.expr, env)
            if e.op == "NOT":
                return not v
            return -v
        if isinstance(e, BinOp):
            a = self.eval_expr(e.left, env)
            b = self.eval_expr(e.right, env)
            if e.op == "+": return a + b
            if e.op == "-": return a - b
            if e.op == "*": return a * b
            if e.op == "/": return a // b
            if e.op == "==": return a == b
            if e.op == "<": return a < b
            if e.op == "<=": return a <= b
            if e.op == "and": return a and b
            if e.op == "or": return a or b
        if isinstance(e, ConsExpr):
            return (self.eval_expr(e.head, env),
                    self.eval_expr(e.tail, env))
        raise RuntimeError("invalid expression")

    def exec(self, s, env):
        if isinstance(s, Skip):
            return env

        if isinstance(s, Seq):
            env = self.exec(s.first, env)
            return self.exec(s.second, env)

        if isinstance(s, Local):
            new_env = env.copy()
            for name in s.names:
                l = self.fresh()
                self.store[l] = "unbound"
                new_env[name] = l
            self.exec(s.body, new_env)
            return env

        if isinstance(s, Assign):
            v = self.eval_expr(s.expr, env)
            l = env[s.name]
            if not s.mutable and self.store[l] != "unbound":
                raise RuntimeError("rebind")
            self.store[l] = v
            return env

        if isinstance(s, If):
            cond = self.eval_expr(s.cond, env)
            return self.exec(
                s.then_branch if cond else s.else_branch, env
            )

        if isinstance(s, ProcDef):
            l = self.fresh()
            env[s.name] = l
            self.store[l] = Closure(
                s.params,
                s.body,
                env.copy()
            )
            return env


        if isinstance(s, Call):
            clo = self.store[env[s.name]]
            call_env = clo.env.copy()
            for p, a in zip(clo.params, s.args):
                l = self.fresh()
                self.store[l] = self.eval_expr(a, env)
                call_env[p] = l
            self.exec(clo.body, call_env)
            return env

        if isinstance(s, Print):
            print(self.eval_expr(s.expr, env))
            return env

        if isinstance(s, Case):
            v = self.eval_expr(s.expr, env)
            if v is None:
                return self.exec(s.nil_branch, env)
            h, t = v
            l1, l2 = self.fresh(), self.fresh()
            self.store[l1] = h
            self.store[l2] = t
            new_env = env.copy()
            new_env[s.head] = l1
            new_env[s.tail] = l2
            self.exec(s.cons_branch, new_env)
            return env

        raise RuntimeError("invalid statement")
