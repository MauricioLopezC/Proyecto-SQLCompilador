'''
# Analizador sintáctico del subconjunto del lenguaje SQL
'''

from ply.lex import lex
from lexer import tokens


# -------------------------------------------------------
# REGLA INICIAL
# -------------------------------------------------------

def p_start(p):
    '''S : SelectStmt
         | AlterStmt'''
    p[0] = ('start', p[1])

# -------------------------------------------------------
# SELECT
# -------------------------------------------------------

def p_select_stmt(p):
    '''SelectStmt : KW_SELECT SelectList KW_FROM ID GroupByClause SEMICOLON'''
    p[0] = ('select', p[2], p[4], p[5])

def p_select_list_single(p):
    '''SelectList : Expr'''
    p[0] = [p[1]]

def p_select_list_multiple(p):
    '''SelectList : Expr COMMA SelectList'''
    p[0] = [p[1]] + p[3]

def p_group_by_clause(p):
    '''GroupByClause : KW_GROUP KW_BY ColumnList'''
    p[0] = ('group_by', p[3])

def p_group_by_clause_empty(p):
    '''GroupByClause : empty'''
    p[0] = None

def p_column_list_single(p):
    '''ColumnList : ID'''
    p[0] = [p[1]]

def p_column_list_multiple(p):
    '''ColumnList : ID COMMA ColumnList'''
    p[0] = [p[1]] + p[3]

# -------------------------------------------------------
# EXPRESIONES
# -------------------------------------------------------

def p_expr_plus(p):
    '''Expr : Term PLUS Expr'''
    p[0] = ('+', p[1], p[3])

def p_expr_minus(p):
    '''Expr : Term MINUS Expr'''
    p[0] = ('-', p[1], p[3])

def p_expr_term(p):
    '''Expr : Term'''
    p[0] = p[1]

def p_term_multi(p):
    '''Term : Factor MULT Term'''
    p[0] = ('*', p[1], p[3])

def p_term_div(p):
    '''Term : Factor DIV Term'''
    p[0] = ('/', p[1], p[3])

def p_term_factor(p):
    '''Term : Factor'''
    p[0] = p[1]

def p_factor_id(p):
    '''Factor : ID'''
    p[0] = ('id', p[1])

def p_factor_number(p):
    '''Factor : NUMBER'''
    p[0] = ('num', p[1])

def p_factor_string(p):
    '''Factor : STRING'''
    p[0] = ('str', p[1])

def p_factor_function(p):
    '''Factor : FunctionCall'''
    p[0] = p[1]

def p_factor_parenthesis(p):
    '''Factor : LPAREN Expr RPAREN'''
    p[0] = p[2]

# -------------------------------------------------------
# FUNCIONES AGREGADAS
# -------------------------------------------------------

def p_function_call_sum(p):
    '''FunctionCall : SUM LPAREN ID RPAREN'''
    p[0] = ('sum', p[3])

def p_function_call_count(p):
    '''FunctionCall : COUNT LPAREN ID RPAREN'''
    p[0] = ('count', p[3])

def p_function_call_avg(p):
    '''FunctionCall : AVG LPAREN ID RPAREN'''
    p[0] = ('avg', p[3])

# -------------------------------------------------------
# ALTER TABLE
# -------------------------------------------------------

def p_alter_stmt(p):
    '''AlterStmt : KW_ALTER KW_TABLE ID KW_ADD ID Type SEMICOLON'''
    p[0] = ('alter', p[3], ('add', p[5], p[6]))

def p_type_int(p):
    '''Type : INT'''
    p[0] = ('type', 'INT')

def p_type_varchar(p):
    '''Type : VARCHAR LPAREN NUMBER RPAREN'''
    p[0] = ('type', 'VARCHAR', p[3])

def p_type_char(p):
    '''Type : CHAR LPAREN NUMBER RPAREN'''
    p[0] = ('type', 'CHAR', p[3])

# -------------------------------------------------------
# PRODUCCIÓN VACÍA (ε)
# -------------------------------------------------------

def p_empty(p):
    'empty :'
    p[0] = None

# -------------------------------------------------------
# ERROR
# -------------------------------------------------------

def p_error(p):
    if p:
        print(f"Error de sintaxis en token '{p.value}' (línea {p.lineno})")
    else:
        print("Error de sintaxis: fin de archivo inesperado")

# -------------------------------------------------------
# CONSTRUCCIÓN DEL PARSER
# -------------------------------------------------------

parser = yacc.yacc()

#Inicializa el contador de líneas
AnLexico.lexer.lineno=0
