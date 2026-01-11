# KLang Interpreter

## Overview

This project implements an interpreter for **KLang**, a small block-structured programming language inspired by Oz.  
The goal of the project is to demonstrate key concepts in programming language theory, including lexical scoping, closures, single-assignment semantics, mutable state, and list processing.

The interpreter strictly follows the formal specification provided in the assignment description.

---

## Language Features

KLang supports the following constructs:

- Sequential execution (`S1; S2`)
- Local variable declarations (`local ... in ... end`)
- Single-assignment (`=`)
- Mutable assignment (`:=`)
- Conditional execution (`if ... then ... else ... end`)
- Procedure definitions and calls
- Lexically scoped closures
- Recursive procedures
- Lists (`nil`, cons `|`, and list literals)
- Pattern matching on lists (`case`)
- Output via `print`

---

## Implementation Architecture

The interpreter is implemented as a three-stage pipeline:

1. **Tokenizer (Lexer)**  
   Converts source code into a stream of tokens while handling keywords, identifiers, literals, and operators.

2. **Parser**  
   A recursive-descent parser constructs an Abstract Syntax Tree (AST) according to the given grammar and operator precedence rules.

3. **Interpreter**  
   Executes the AST using an explicit environment–store model, faithfully implementing the formal semantics of KLang.

---

## Runtime Model

- **Environment (ρ)**: Maps identifiers to memory locations.
- **Store (σ)**: Maps memory locations to values or the special `unbound` marker.
- **Values** include integers, booleans, lists (`Nil` and `Cons`), and procedure closures.

This two-level model enables lexical scoping, closures, and mutable state.

---

## Closures and Scoping

Procedure definitions create closures that capture the lexical environment at definition time.  
Procedure calls execute the body in the captured environment extended with parameter bindings, ensuring correct lexical scoping and supporting recursion.

---

## Error Handling

The interpreter raises runtime errors for:
- Rebinding under single-assignment
- Use of unbound variables
- Invalid operator operands
- Division by zero
- Invalid procedure calls
- Invalid list pattern matching

---

## Usage

The interpreter is executed using the provided `run.bat` script:

```bat
run.bat program.kl
