#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reto evaluado — Tema 1: tokenización formal vs. BPE.

Implementa el lexer del mini-lenguaje y el tokenizador BPE del enunciado,
y reproduce las tablas de la sección 5 del informe.
"""

import re

MERGES = [
    ("t", "o"), ("to", "k"), ("tok", "e"), ("toke", "n"),
    ("token", "i"), ("tokeni", "z"), ("tokeniz", "a"), ("tokeniza", "r"),
    ("c", "i"), ("ci", "ó"), ("ció", "n"),
]

SPEC = [
    (r"[a-zA-Z_][a-zA-Z0-9_]*", "ID"),
    (r"[0-9]+(\.[0-9]+)?", "NUM"),
    (r"=", "ASSIGN"),
    (r"\*", "STAR"),
    (r";", "SEMI"),
    (r"#[^\n]*", "COMMENT"),
    (r"\s+", "WS"),
]

LINE = "total = precio * 1.16;  # el total sube un 16 por ciento"


def bpe(word):
    """Aplica las fusiones BPE en orden, de izquierda a derecha."""
    symbols = list(word)
    for left, right in MERGES:
        out, i = [], 0
        while i < len(symbols):
            if i + 1 < len(symbols) and symbols[i] == left and symbols[i + 1] == right:
                out.append(left + right)
                i += 2
            else:
                out.append(symbols[i])
                i += 1
        symbols = out
    return symbols


def lexer(source):
    """Analizador léxico con regla de la coincidencia más larga."""
    tokens, pos = [], 0
    while pos < len(source):
        for pattern, name in SPEC:
            match = re.match(pattern, source[pos:])
            if match:
                lexeme = match.group(0)
                if name != "WS":
                    tokens.append((name, lexeme))
                pos += len(lexeme)
                break
        else:
            raise SyntaxError(f"Error léxico en la posición {pos}: {source[pos]!r}")
    return tokens


def main():
    print("Línea de entrada:")
    print(f"  {LINE}\n")

    print("1) Tokenización formal (lexer)")
    formal = lexer(LINE)
    for i, (name, lexeme) in enumerate(formal, 1):
        print(f"  {i:>2}. {name:<8} {lexeme}")
    print(f"  Total: {len(formal)} tokens\n")

    comment = next(lexeme.lstrip("# ").strip() for name, lexeme in formal if name == "COMMENT")
    words = comment.split()

    print("2) Tokenización BPE del comentario")
    total = 0
    for w in words:
        pieces = bpe(w)
        total += len(pieces)
        print(f"  {w:<8} -> {' | '.join(pieces):<24} ({len(pieces)})")
    print(f"  Total: {total} tokens")
    print(f"  Fertilidad: {total / len(words):.1f} tokens por palabra\n")

    print("3) Contraste")
    print(f"  Lexer formal: {len(formal)} tokens (comentario descartado)")
    print(f"  BPE:          {total} tokens (todo conservado)\n")

    print("4) Palabras del corpus de entrenamiento")
    for w in ("token", "tokenizar", "tokenización", "tokens"):
        print(f"  {w:<14} -> {' | '.join(bpe(w))}")


if __name__ == "__main__":
    main()
