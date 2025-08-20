import ply.lex as lex
import ply.yacc as yacc

tokens = [
    'IDENTIFIER',
    'NUMBER',
    'PLUS', 'MINUS', 'TIMES', 'DIVIDE', 'EQUALS', 'COLON',
    'LPAREN', 'RPAREN', 'STRING', 'COMMA'
]

reserved = {
    'try': 'TRY',
    'except': 'EXCEPT',
    'import': 'IMPORT',
    'open': 'OPEN',
    'r': 'READ_MODE',
    'w': 'WRITE_MODE',
    'a': 'APPEND_MODE'
}

tokens += list(reserved.values())

t_PLUS    = r'\+'
t_MINUS   = r'-'
t_TIMES   = r'\*'
t_DIVIDE  = r'/'
t_EQUALS  = r'='
t_COLON   = r':'
t_LPAREN  = r'\('
t_RPAREN  = r'\)'
t_COMMA   = r','

def t_STRING(t):
    r'\"([^\\\n]|(\\.))*?\"'
    t.value = t.value[1:-1]
    return t

def t_IDENTIFIER(t):
    r'[a-zA-Z_][a-zA-Z_0-9]*'
    t.type = reserved.get(t.value, 'IDENTIFIER')
    return t

def t_NUMBER(t):
    r'\d+(\.\d+)?'
    t.value = float(t.value) if '.' in t.value else int(t.value)
    return t

t_ignore = '\t '

def t_error(t):
    print(f"Illegal character '{t.value[0]}'")
    t.lexer.skip(1)

lexer = lex.lex()

def p_statement(p):
    '''statement : assignment
                 | arithmetic
                 | try_except_block
                 | import_statement
                 | file_open_statement'''
    pass

def p_assignment(p):
    '''assignment : IDENTIFIER EQUALS expression'''
    pass

def p_expression(p):
    '''expression : NUMBER
                  | IDENTIFIER
                  | STRING
                  | LPAREN expression RPAREN'''
    pass

def p_arithmetic(p):
    '''arithmetic : expression PLUS expression
                  | expression MINUS expression
                  | expression TIMES expression
                  | expression DIVIDE expression'''
    pass

def p_try_except_block(p):
    '''try_except_block : TRY COLON statement EXCEPT COLON statement'''
    pass

def p_import_statement(p):
    '''import_statement : IMPORT IDENTIFIER'''
    pass

def p_file_open_statement(p):
    '''file_open_statement : OPEN LPAREN STRING COMMA mode RPAREN'''
    pass

def p_mode(p):
    '''mode : READ_MODE
            | WRITE_MODE
            | APPEND_MODE'''
    pass

def p_empty(p):
    'empty :'
    pass

def p_error(p):
    raise SyntaxError

parser = yacc.yacc()

while True:
    s = input('Enter a Python statement: ')
    try:
        result = parser.parse(s)
        print("The syntax is correct")
    except SyntaxError:
        print("The syntax is invalid")
