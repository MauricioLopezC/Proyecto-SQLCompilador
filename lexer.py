'''
# Analizador lexico del subconjunto del lenguaje SQL
'''

from ply.lex import lex

# Palabras reservadas (se reconocen vía ID)
reserved = {
    'select': 'KW_SELECT',
    'from': 'KW_FROM',
    'where': 'KW_WHERE',
    'group': 'KW_GROUP',
    'by': 'KW_BY',
    'alter': 'KW_ALTER',
    'table': 'KW_TABLE',
    'add': 'KW_ADD',
    'int': 'INT',
    'varchar': 'VARCHAR',
    'char': 'CHAR',
    'sum': 'SUM',
    'count': 'COUNT',
    'avg': 'AVG',
    'and': 'AND',
    'or': 'OR'
}


# Lista de tokens
tokens = [
  # Operadores aritméticos
    'PLUS', 'MINUS', 'MULT', 'DIV',

    # Operadores relacionales
    'EQ', 'NEQ', 'LT', 'LTE', 'GT', 'GTE',

    # Paréntesis, comas
    'LPAREN', 'RPAREN', 'COMMA', 'SEMICOLON'

    # Literales
    'NUMBER', 'STRING',

    # Identificadores
    'ID',

    # Comentarios
    'COMMENT'
] + list(reserved.values())



# Definicion de Tokens (Regex)

# Operadores aritméticos
t_PLUS  = r'\+'
t_MINUS = r'-'
t_MULT  = r'\*'
t_DIV   = r'/'

# Operadores relacionales
t_EQ  = r'='
t_NEQ = r'<>'
t_LT = r'<'
t_LTE = r'<='
t_GT = r'>'
t_GTE = r'>='

# Paréntesis y coma
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_COMMA  = r','
t_SEMICOLON = r';'

# ignorar espacios, tabs y saltos de lineas
t_ignore = ' \t\r'

# TOkens con funciones

# Identificadores y palabras reservadas,
# si no es una palabra reservada, lo toma como ID
def t_ID(t):
    r'[A-Za-z_][A-Za-z0-9_]*'
    t.type = reserved.get(t.value.lower(), 'ID')  # case-insensitive
    return t

# Números enteros
def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

# Cadenas entre comillas simples
def t_STRING(t):
    r"'([^']*)'"
    t.value = t.value[1:-1]  # quitar comillas
    return t

# Comentarios multilínea estilo /* ... */
def t_COMMENT(t):
    r'/\*[\s\S]*?\*/'
    pass  # se ignoran


# Manejo de errores
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    print(f"Illegal character '{t.value[0]}' at line {t.lexer.lineno}")
    t.lexer.skip(1)


#Construccion del lexer
lexer = lex()
