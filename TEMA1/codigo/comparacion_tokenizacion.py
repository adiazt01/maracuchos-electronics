import re

# --- TOKENIZADOR FORMAL (Estilo Análisis Léxico de Compiladores) ---
TOKEN_SPECS = [
    ("KEYWORD",   r"\b(if|else|while|return)\b"),
    ("NUMBER",    r"\b\d+(\.\d+)?\b"),
    ("IDENT",     r"\b[a-zA-Z_][a-zA-Z0-9_]*\b"),
    ("OP",        r"[=+\-*/]"),
    ("DELIM",     r"[;(),.]"),
    ("SKIP",      r"[ \t]+"),
    ("MISMATCH",  r"."),
]

MASTER_REGEX = re.compile("|".join(f"(?P<{name}>{pattern})" for name, pattern in TOKEN_SPECS))

def lexer_formal(codigo):
    tokens = []
    for match in MASTER_REGEX.finditer(codigo):
        tipo = match.lastgroup
        valor = match.group()
        if tipo == "SKIP":
            continue
        elif tipo == "MISMATCH":
            raise SyntaxError(f"Error léxico -> carácter no permitido '{valor}'")
        tokens.append((tipo, valor))
    return tokens


# --- TOKENIZADOR ESTILO NLP (Simulación de subpalabras / BPE simplificado) ---
VOCAB_SUBPALABRAS = {"precio", "sub", "ió", "25", "más", "5", "bolívar", "es", "ing", ".", "des", "compil", "ación"}

def tokenizador_nlp_simulado(texto):
    piezas_iniciales = re.findall(r"\w+|[^\w\s]", texto.lower())
    tokens_nlp = []
    for pieza in piezas_iniciales:
        if pieza in VOCAB_SUBPALABRAS or len(pieza) <= 3:
            tokens_nlp.append(pieza)
        else:
            mitad = len(pieza) // 2
            tokens_nlp.extend([pieza[:mitad], "##" + pieza[mitad:]])
    return tokens_nlp


# --- FUNCIÓN PARA MOSTRAR RESULTADOS ORDENADOS EN CONSOLA ---
def mostrar_comparacion(titulo, entrada_formal, entrada_nlp):
    print("=" * 60)
    print(f" {titulo}")
    print("=" * 60)

    print(f"\n[1] ENTRADA FORMAL: {entrada_formal}")
    try:
        tokens_f = lexer_formal(entrada_formal)
        for i, (tipo, valor) in enumerate(tokens_f, 1):
            print(f"    Token {i:02d} -> Tipo: {tipo:<8} | Valor: '{valor}'")
    except SyntaxError as e:
        print(f"    [!] {e}")

    print(f"\n[2] ENTRADA NLP:    \"{entrada_nlp}\"")
    tokens_n = tokenizador_nlp_simulado(entrada_nlp)
    print(f"    Subtokens ({len(tokens_n)}): {' | '.join(tokens_n)}\n")


# =====================================================================
# EJECUCIÓN DE LOS 3 EJEMPLOS
# =====================================================================
mostrar_comparacion(
    "EJEMPLO 1: Código vs. Lenguaje Natural",
    "precio = 25 + 5;",
    "El precio subió 25 más 5 bolívares"
)

mostrar_comparacion(
    "EJEMPLO 2: Rol estricto de símbolos vs. Puntuación contextual",
    "usuario.nombre = 3.14;",
    "El Ing. Márquez explicó el tema 3.14."
)

mostrar_comparacion(
    "EJEMPLO 3: Términos fuera de regla vs. Subpalabras en NLP",
    "precio = 25 @ 5;",
    "La descompilación asistida funciona bien"
)
