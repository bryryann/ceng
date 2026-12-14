# Atividade - Linguagens formais e autômatos

import sys
from dataclasses import dataclass, fields, is_dataclass
from typing import Optional

# 1. ANÁLISE LÉXICA 

trn = {
    # AND
    ('S0', 'a'): 'S1',
    ('S1', 'n'): 'S2',
    ('S2', 'd'): 'S3',

    # ARRAY
    ('S1', 'r'): 'S4',
    ('S4', 'r'): 'S5',
    ('S5', 'a'): 'S6',
    ('S6', 'y'): 'S7',

    # BEGIN
    ('S0', 'b'): 'S8',
    ('S8', 'e'): 'S9',
    ('S9', 'g'): 'S10',
    ('S10', 'i'): 'S11',
    ('S11', 'n'): 'S12',

    # CASE
    ('S0', 'c'): 'S13',
    ('S13', 'a'): 'S14',
    ('S14', 's'): 'S15',
    ('S15', 'e'): 'S16',

    # CONST
    ('S13', 'o'): 'S17',
    ('S17', 'n'): 'S18',
    ('S18', 's'): 'S19',
    ('S19', 't'): 'S20',

    # DIV
    ('S0', 'd'): 'S21',
    ('S21', 'i'): 'S22',
    ('S22', 'v'): 'S23',

    # DO
    ('S21', 'o'): 'S24',

    # DOWNTO
    ('S24', 'w'): 'S25',
    ('S25', 'n'): 'S26',
    ('S26', 't'): 'S27',
    ('S27', 'o'): 'S28',

    # ELSE
    ('S0', 'e'): 'S29',
    ('S29', 'l'): 'S30',
    ('S30', 's'): 'S31',
    ('S31', 'e'): 'S32',

    # END
    ('S29', 'n'): 'S33',
    ('S33', 'd'): 'S34',

    # FILE
    ('S0', 'f'): 'S35',
    ('S35', 'i'): 'S36',
    ('S36', 'l'): 'S37',
    ('S37', 'e'): 'S38',

    # FOR
    ('S35', 'o'): 'S39',
    ('S39', 'r'): 'S40',

    # FUNCTION
    ('S35', 'u'): 'S41',
    ('S41', 'n'): 'S42',
    ('S42', 'c'): 'S43',
    ('S43', 't'): 'S44',
    ('S44', 'i'): 'S45',
    ('S45', 'o'): 'S46',
    ('S46', 'n'): 'S47',

    # GOTO
    ('S0', 'g'): 'S48',
    ('S48', 'o'): 'S49',
    ('S49', 't'): 'S50',
    ('S50', 'o'): 'S51',

    # IF
    ('S0', 'i'): 'S52',
    ('S52', 'f'): 'S53',

    # IN
    ('S52', 'n'): 'S54',

    # LABEL
    ('S0', 'l'): 'S55',
    ('S55', 'a'): 'S56',
    ('S56', 'b'): 'S57',
    ('S57', 'e'): 'S58',
    ('S58', 'l'): 'S59',

    # MOD
    ('S0', 'm'): 'S60',
    ('S60', 'o'): 'S61',
    ('S61', 'd'): 'S62',

    # NIL
    ('S0', 'n'): 'S63',
    ('S63', 'i'): 'S64',
    ('S64', 'l'): 'S65',

    # NOT
    ('S63', 'o'): 'S66',
    ('S66', 't'): 'S67',

    # OF
    ('S0', 'o'): 'S68',
    ('S68', 'f'): 'S69',

    # OR
    ('S68', 'r'): 'S70',

    # PACKED
    ('S0', 'p'): 'S71',
    ('S71', 'a'): 'S72',
    ('S72', 'c'): 'S73',
    ('S73', 'k'): 'S74',
    ('S74', 'e'): 'S75',
    ('S75', 'd'): 'S76',

    # PROCEDURE
    ('S71', 'r'): 'S77',
    ('S77', 'o'): 'S78',
    ('S78', 'c'): 'S79',
    ('S79', 'e'): 'S80',
    ('S80', 'd'): 'S81',
    ('S81', 'u'): 'S82',
    ('S82', 'r'): 'S83',
    ('S83', 'e'): 'S84',

    # PROGRAM
    ('S78', 'g'): 'S85',
    ('S85', 'r'): 'S86',
    ('S86', 'a'): 'S87',
    ('S87', 'm'): 'S88',

    # RECORD
    ('S0', 'r'): 'S125',
    ('S125', 'e'): 'S89',
    ('S89', 'c'): 'S90',
    ('S90', 'o'): 'S91',
    ('S91', 'r'): 'S92',
    ('S92', 'd'): 'S93',

    # REPEAT
    ('S89', 'p'): 'S94',
    ('S94', 'e'): 'S95',
    ('S95', 'a'): 'S96',
    ('S96', 't'): 'S97',

    # SET
    ('S0', 's'): 'S98',
    ('S98', 'e'): 'S99',
    ('S99', 't'): 'S100',

    # THEN
    ('S0', 't'): 'S101',
    ('S101', 'h'): 'S102',
    ('S102', 'e'): 'S103',
    ('S103', 'n'): 'S104',

    # TO
    ('S101', 'o'): 'S105',

    # TYPE
    ('S101', 'y'): 'S106',
    ('S106', 'p'): 'S107',
    ('S107', 'e'): 'S108',

    # UNTIL
    ('S0', 'u'): 'S109',
    ('S109', 'n'): 'S110',
    ('S110', 't'): 'S111',
    ('S111', 'i'): 'S112',
    ('S112', 'l'): 'S113',

    # VAR
    ('S0', 'v'): 'S114',
    ('S114', 'a'): 'S115',
    ('S115', 'r'): 'S116',

    # WHILE
    ('S0', 'w'): 'S117',
    ('S117', 'h'): 'S118',
    ('S118', 'i'): 'S119',
    ('S119', 'l'): 'S120',
    ('S120', 'e'): 'S121',

    # WITH
    ('S117', 'i'): 'S122',
    ('S122', 't'): 'S123',
    ('S123', 'h'): 'S124',
}

res = {
    'S3': 'and',
    'S7': 'array',
    'S12': 'begin',
    'S16': 'case',
    'S20': 'const',
    'S23': 'div',
    'S24': 'do',
    'S28': 'downto',
    'S32': 'else',
    'S34': 'end',
    'S38': 'file',
    'S40': 'for',
    'S47': 'function',
    'S51': 'goto',
    'S53': 'if',
    'S54': 'in',
    'S59': 'label',
    'S62': 'mod',
    'S65': 'nil',
    'S67': 'not',
    'S69': 'of',
    'S70': 'or',
    'S76': 'packed',
    'S84': 'procedure',
    'S88': 'program',
    'S93': 'record',
    'S97': 'repeat',
    'S100': 'set',
    'S104': 'then',
    'S105': 'to',
    'S108': 'type',
    'S113': 'until',
    'S116': 'var',
    'S121': 'while',
    'S124': 'with',
}


class AnalisadorLexico:
    def __init__(self, trn, res):
        self.trn = trn
        self.res = res

    def palavra_reservada(self, palavra):
        estado = 'S0'

        for caractere in palavra.lower():
            transicao = (estado, caractere)
            if transicao not in self.trn:
                return False
            estado = self.trn[transicao]

        return estado in self.res

    def analisar(self, codigo):
        tokens = []

        i = 0
        linha = 1

        operadores = {
            '+': 'SOMA',
            '-': 'SUBTRACAO',
            '*': 'MULTIPLICACAO',
            '/': 'DIVISAO',
            '=': 'IGUAL',
            '<': 'MENOR',
            '>': 'MAIOR',
            '<=': 'MENOR_IGUAL',
            '>=': 'MAIOR_IGUAL',
            '<>': 'DIFERENTE',
            ':=': 'ATRIBUICAO'
        }

        delimitadores = {
            ';': 'PONTO_E_VIRGULA',
            ',': 'VIRGULA',
            '.': 'PONTO',
            ':': 'DOIS_PONTOS',
            '(': 'ABRE_PARENTESE',
            ')': 'FECHA_PARENTESE',
            '[': 'ABRE_COLCHETE',
            ']': 'FECHA_COLCHETE'
        }

        while i < len(codigo):
            c = codigo[i]

            # espaços e quebras de linha
            if c.isspace():
                if c == '\n':
                    linha += 1
                i += 1
                continue

            # comentários { ... }
            if c == '{':
                i += 1
                while i < len(codigo) and codigo[i] != '}':
                    if codigo[i] == '\n':
                        linha += 1
                    i += 1

                if i >= len(codigo):
                    tokens.append(('ERRO', 'Comentário não fechado', linha))
                    break

                i += 1
                continue

            # identificadores e palavras reservadas
            if c.isalpha() or c == '_':
                inicio = i
                while i < len(codigo) and (codigo[i].isalnum() or codigo[i] == '_'):
                    i += 1

                palavra = codigo[inicio:i]
                if self.palavra_reservada(palavra):
                    tokens.append(('PALAVRA_RESERVADA', palavra.lower(), linha))
                else:
                    tokens.append(('IDENTIFICADOR', palavra, linha))
                continue

            # números inteiros e reais (ex.: 10, 3.14)
            if c.isdigit():
                inicio = i
                while i < len(codigo) and codigo[i].isdigit():
                    i += 1

                if (i + 1 < len(codigo) and codigo[i] == '.'
                        and codigo[i + 1].isdigit()):
                    i += 1
                    while i < len(codigo) and codigo[i].isdigit():
                        i += 1
                    tokens.append(('REAL', codigo[inicio:i], linha))
                else:
                    tokens.append(('NUMERO', codigo[inicio:i], linha))
                continue

            # strings 'texto'
            if c == "'":
                inicio = i
                i += 1
                while i < len(codigo) and codigo[i] != "'":
                    if codigo[i] == '\n':
                        linha += 1
                    i += 1

                if i >= len(codigo):
                    tokens.append(('ERRO', 'String não fechada', linha))
                    break

                i += 1
                tokens.append(('STRING', codigo[inicio:i], linha))
                continue

            # operadores de dois caracteres
            if i + 1 < len(codigo):
                op = codigo[i:i + 2]
                if op in operadores:
                    tokens.append((operadores[op], op, linha))
                    i += 2
                    continue

            # operadores de um caractere
            if c in operadores:
                tokens.append((operadores[c], c, linha))
                i += 1
                continue

            # delimitadores
            if c in delimitadores:
                tokens.append((delimitadores[c], c, linha))
                i += 1
                continue

            tokens.append(('ERRO', c, linha))
            i += 1

        return tokens


# 2. ANÁLISE SINTÁTICA

# --- nós da árvore sintática abstrata ---------------------------------

@dataclass
class Programa:
    nome: str
    declaracoes: list
    corpo: object
    linha: int = 0


@dataclass
class Declaracao:
    nomes: list              # [(nome, linha), ...]
    tipo: str
    linha: int = 0           # linha onde o tipo aparece


@dataclass
class Composto:
    comandos: list
    linha: int = 0


@dataclass
class Atribuicao:
    nome: str
    expr: object
    linha: int = 0


@dataclass
class If:
    condicao: object
    entao: object
    senao: Optional[object] = None
    linha: int = 0


@dataclass
class While:
    condicao: object
    corpo: object
    linha: int = 0


@dataclass
class Chamada:
    nome: str
    args: list
    linha: int = 0


@dataclass
class Literal:
    valor: object
    tipo: str
    linha: int = 0


@dataclass
class Var:
    nome: str
    linha: int = 0


@dataclass
class Unario:
    op: str
    operando: object
    linha: int = 0


@dataclass
class BinOp:
    op: str
    esq: object
    dir: object
    linha: int = 0


class ErroSintatico(Exception):
    pass


RELACIONAIS = {
    'IGUAL', 'MENOR', 'MAIOR', 'MENOR_IGUAL', 'MAIOR_IGUAL', 'DIFERENTE'
}


class AnalisadorSintatico:
    """
    Gramática reconhecida:

    programa    -> 'program' ID ';' bloco '.'
    bloco       -> [ declaracoes ] composto
    declaracoes -> 'var' { ID {',' ID} ':' ID ';' }
    composto    -> 'begin' comandos 'end'
    comandos    -> [ comando { ';' comando } [';'] ]
    comando     -> atribuicao | chamada | if | while | composto
    atribuicao  -> ID ':=' expressao
    chamada     -> ID [ '(' expressao {',' expressao} ')' ]
    if          -> 'if' expressao 'then' comando [ 'else' comando ]
    while       -> 'while' expressao 'do' comando
    expressao   -> expr_simples [ relop expr_simples ]
    expr_simples-> [ '+' | '-' ] termo { ('+' | '-' | 'or') termo }
    termo       -> fator { ('*' | '/' | 'div' | 'mod' | 'and') fator }
    fator       -> NUMERO | REAL | STRING | ID | '(' expressao ')' | 'not' fator
    """

    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    # --- utilitários ---------------------------------------------------

    def token_atual(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]

        ultima_linha = self.tokens[-1][2] if self.tokens else 1
        return ('FIM', '', ultima_linha)

    def avancar(self):
        self.pos += 1

    def erro(self, esperado):
        tipo, valor, linha = self.token_atual()
        encontrado = 'fim do arquivo' if tipo == 'FIM' else f"'{valor}'"
        raise ErroSintatico(
            f"Erro sintático na linha {linha}: "
            f"esperado {esperado}, encontrado {encontrado}"
        )

    def consumir(self, tipo):
        token = self.token_atual()
        if token[0] == tipo:
            self.avancar()
            return token
        self.erro(tipo)

    def eh_palavra(self, palavra):
        tipo, valor, _ = self.token_atual()
        return tipo == 'PALAVRA_RESERVADA' and valor == palavra

    def consumir_palavra(self, palavra):
        token = self.token_atual()
        if self.eh_palavra(palavra):
            self.avancar()
            return token
        self.erro(f"'{palavra}'")

    # --- regras da gramática -------------------------------------------

    def analisar(self):
        arvore = self.programa()

        if self.token_atual()[0] != 'FIM':
            self.erro('fim do programa')

        return arvore

    def programa(self):
        linha = self.consumir_palavra('program')[2]
        nome = self.consumir('IDENTIFICADOR')[1]
        self.consumir('PONTO_E_VIRGULA')

        declaracoes, corpo = self.bloco()

        self.consumir('PONTO')
        return Programa(nome, declaracoes, corpo, linha)

    def bloco(self):
        declaracoes = []
        if self.eh_palavra('var'):
            declaracoes = self.declaracoes()

        corpo = self.composto()
        return declaracoes, corpo

    def declaracoes(self):
        self.consumir_palavra('var')
        lista = []

        while self.token_atual()[0] == 'IDENTIFICADOR':
            _, nome, linha = self.consumir('IDENTIFICADOR')
            nomes = [(nome, linha)]

            while self.token_atual()[0] == 'VIRGULA':
                self.consumir('VIRGULA')
                _, nome, linha = self.consumir('IDENTIFICADOR')
                nomes.append((nome, linha))

            self.consumir('DOIS_PONTOS')
            _, tipo, linha_tipo = self.consumir('IDENTIFICADOR')
            self.consumir('PONTO_E_VIRGULA')

            lista.append(Declaracao(nomes, tipo, linha_tipo))

        return lista

    def composto(self):
        linha = self.consumir_palavra('begin')[2]
        comandos = self.comandos()
        self.consumir_palavra('end')
        return Composto(comandos, linha)

    def comandos(self):
        lista = []

        while not self.eh_palavra('end'):
            lista.append(self.comando())

            if self.token_atual()[0] == 'PONTO_E_VIRGULA':
                self.consumir('PONTO_E_VIRGULA')
            else:
                break

        return lista

    def comando(self):
        tipo, valor, _ = self.token_atual()

        if tipo == 'IDENTIFICADOR':
            proximo = (self.tokens[self.pos + 1][0]
                       if self.pos + 1 < len(self.tokens) else None)
            if proximo == 'ATRIBUICAO':
                return self.atribuicao()
            return self.chamada()

        if tipo == 'PALAVRA_RESERVADA':
            if valor == 'if':
                return self.comando_if()
            if valor == 'while':
                return self.comando_while()
            if valor == 'begin':
                return self.composto()

        self.erro('um comando')

    def atribuicao(self):
        _, nome, linha = self.consumir('IDENTIFICADOR')
        self.consumir('ATRIBUICAO')
        expr = self.expressao()
        return Atribuicao(nome, expr, linha)

    def chamada(self):
        _, nome, linha = self.consumir('IDENTIFICADOR')
        args = []

        if self.token_atual()[0] == 'ABRE_PARENTESE':
            self.consumir('ABRE_PARENTESE')
            args.append(self.expressao())

            while self.token_atual()[0] == 'VIRGULA':
                self.consumir('VIRGULA')
                args.append(self.expressao())

            self.consumir('FECHA_PARENTESE')

        return Chamada(nome, args, linha)

    def comando_if(self):
        linha = self.consumir_palavra('if')[2]
        condicao = self.expressao()
        self.consumir_palavra('then')
        entao = self.comando()

        senao = None
        if self.eh_palavra('else'):
            self.consumir_palavra('else')
            senao = self.comando()

        return If(condicao, entao, senao, linha)

    def comando_while(self):
        linha = self.consumir_palavra('while')[2]
        condicao = self.expressao()
        self.consumir_palavra('do')
        corpo = self.comando()
        return While(condicao, corpo, linha)

    # --- expressões (com precedência de operadores) --------------------

    def expressao(self):
        esq = self.expressao_simples()

        tipo, valor, linha = self.token_atual()
        if tipo in RELACIONAIS:
            self.avancar()
            dir_ = self.expressao_simples()
            return BinOp(valor, esq, dir_, linha)

        return esq

    def expressao_simples(self):
        tipo, valor, linha = self.token_atual()

        if tipo in ('SOMA', 'SUBTRACAO'):
            self.avancar()
            no = Unario(valor, self.termo(), linha)
        else:
            no = self.termo()

        while True:
            tipo, valor, linha = self.token_atual()
            if tipo in ('SOMA', 'SUBTRACAO') or self.eh_palavra('or'):
                self.avancar()
                no = BinOp(valor, no, self.termo(), linha)
            else:
                break

        return no

    def termo(self):
        no = self.fator()

        while True:
            tipo, valor, linha = self.token_atual()
            if (tipo in ('MULTIPLICACAO', 'DIVISAO')
                    or (tipo == 'PALAVRA_RESERVADA'
                        and valor in ('div', 'mod', 'and'))):
                self.avancar()
                no = BinOp(valor, no, self.fator(), linha)
            else:
                break

        return no

    def fator(self):
        tipo, valor, linha = self.token_atual()

        if tipo == 'NUMERO':
            self.avancar()
            return Literal(int(valor), 'integer', linha)

        if tipo == 'REAL':
            self.avancar()
            return Literal(float(valor), 'real', linha)

        if tipo == 'STRING':
            self.avancar()
            texto = valor[1:-1]
            return Literal(texto, 'char' if len(texto) == 1 else 'string', linha)

        if tipo == 'IDENTIFICADOR':
            self.avancar()
            return Var(valor, linha)

        if tipo == 'ABRE_PARENTESE':
            self.avancar()
            no = self.expressao()
            self.consumir('FECHA_PARENTESE')
            return no

        if self.eh_palavra('not'):
            self.avancar()
            return Unario('not', self.fator(), linha)

        self.erro("identificador, número, string ou '('")


# 3. ANÁLISE SEMÂNTICA

NUMERICOS = {'integer', 'real'}
TEXTO = {'char', 'string'}
TIPOS_BASICOS = {'integer', 'real', 'boolean', 'char', 'string'}
ERRO = 'erro'    # tipo especial: já houve erro, evita erros em cascata


@dataclass
class Simbolo:
    nome: str
    categoria: str               # 'tipo', 'variavel', 'constante',
                                 # 'procedimento' ou 'programa'
    tipo: Optional[str] = None
    linha: int = 0
    lido: bool = False           # o valor da variável foi usado
    atribuido: bool = False      # a variável recebeu algum valor
    avisou_init: bool = False    # já avisamos sobre uso sem inicialização


class TabelaSimbolos:
    """Pilha de escopos: o escopo mais interno fica no topo."""

    def __init__(self):
        self.escopos = []        # lista de (nome_do_escopo, dict)

    def abrir_escopo(self, nome):
        self.escopos.append((nome, {}))

    def fechar_escopo(self):
        return self.escopos.pop()

    def declarar(self, simbolo):
        _, tabela = self.escopos[-1]
        chave = simbolo.nome.lower()      # Pascal não diferencia maiúsculas

        if chave in tabela:
            return False

        tabela[chave] = simbolo
        return True

    def buscar_local(self, nome):
        return self.escopos[-1][1].get(nome.lower())

    def buscar(self, nome):
        for _, tabela in reversed(self.escopos):
            if nome.lower() in tabela:
                return tabela[nome.lower()]
        return None


class AnalisadorSemantico:
    """
    Verificações realizadas:
      - identificador declarado mais de uma vez no mesmo escopo
      - tipo desconhecido em declaração de variável
      - uso de variável / procedimento não declarado
      - uso de identificador com categoria errada (ex.: tipo como valor)
      - compatibilidade de tipos em atribuições (integer -> real é permitido)
      - compatibilidade de tipos dos operandos de cada operador
      - condições de if/while devem ser boolean
      - divisão por zero literal (/, div, mod)
      - chamadas de write/writeln/read/readln
      - avisos: variável nunca usada, nunca lida, possível uso sem valor
    """

    def __init__(self):
        self.tabela = TabelaSimbolos()
        self.erros = []          # (linha, mensagem)
        self.avisos = []         # (linha, mensagem)
        self.escopo_programa = None
        self._registrar_predefinidos()

    # --- infraestrutura ------------------------------------------------

    def erro(self, linha, mensagem):
        self.erros.append((linha, mensagem))

    def aviso(self, linha, mensagem):
        self.avisos.append((linha, mensagem))

    def _registrar_predefinidos(self):
        self.tabela.abrir_escopo('predefinido')

        for tipo in sorted(TIPOS_BASICOS):
            self.tabela.declarar(Simbolo(tipo, 'tipo', tipo))

        for nome in ('true', 'false'):
            self.tabela.declarar(
                Simbolo(nome, 'constante', 'boolean', atribuido=True))

        for nome in ('write', 'writeln', 'read', 'readln'):
            self.tabela.declarar(Simbolo(nome, 'procedimento'))

    @staticmethod
    def _descricao(categoria):
        return {
            'tipo': 'um tipo',
            'procedimento': 'um procedimento',
            'programa': 'o nome do programa',
            'variavel': 'uma variável',
            'constante': 'uma constante',
        }.get(categoria, categoria)

    @staticmethod
    def _compativel_atribuicao(destino, origem):
        if destino == origem:
            return True
        if destino == 'real' and origem == 'integer':
            return True                       # promoção implícita
        if destino == 'string' and origem == 'char':
            return True
        return False

    # --- ponto de entrada ----------------------------------------------

    def analisar(self, programa):
        self.tabela.abrir_escopo('programa')
        self.tabela.declarar(
            Simbolo(programa.nome, 'programa', None, programa.linha))

        for declaracao in programa.declaracoes:
            self.declaracao(declaracao)

        self.comando(programa.corpo)

        self.escopo_programa = self.tabela.fechar_escopo()
        self._avisos_de_uso()

        return not self.erros

    def _avisos_de_uso(self):
        _, tabela = self.escopo_programa

        for simbolo in tabela.values():
            if simbolo.categoria != 'variavel':
                continue

            if not simbolo.lido and not simbolo.atribuido:
                self.aviso(simbolo.linha,
                           f"Variável '{simbolo.nome}' declarada mas nunca utilizada")
            elif not simbolo.lido:
                self.aviso(simbolo.linha,
                           f"Variável '{simbolo.nome}' recebe valor mas nunca é lida")

    # --- declarações ---------------------------------------------------

    def declaracao(self, decl):
        simbolo_tipo = self.tabela.buscar(decl.tipo)

        if simbolo_tipo is None or simbolo_tipo.categoria != 'tipo':
            self.erro(decl.linha, f"Tipo '{decl.tipo}' desconhecido")
            tipo = ERRO
        else:
            tipo = simbolo_tipo.nome.lower()

        for nome, linha in decl.nomes:
            if not self.tabela.declarar(Simbolo(nome, 'variavel', tipo, linha)):
                anterior = self.tabela.buscar_local(nome)
                if anterior.categoria == 'programa':
                    detalhe = "é o nome do programa"
                else:
                    detalhe = f"já declarado na linha {anterior.linha}"
                self.erro(linha, f"Identificador '{nome}' {detalhe}")

    # --- comandos ------------------------------------------------------

    def comando(self, no):
        if isinstance(no, Composto):
            for filho in no.comandos:
                self.comando(filho)

        elif isinstance(no, Atribuicao):
            self.atribuicao(no)

        elif isinstance(no, If):
            self.condicao(no.condicao, 'if')
            self.comando(no.entao)
            if no.senao is not None:
                self.comando(no.senao)

        elif isinstance(no, While):
            self.condicao(no.condicao, 'while')
            self.comando(no.corpo)

        elif isinstance(no, Chamada):
            self.chamada(no)

    def condicao(self, expr, comando):
        tipo = self.expressao(expr)

        if tipo not in ('boolean', ERRO):
            self.erro(expr.linha,
                      f"A condição do '{comando}' deve ser boolean, "
                      f"mas a expressão é {tipo}")

    def atribuicao(self, no):
        simbolo = self.tabela.buscar(no.nome)
        destino = ERRO

        if simbolo is None:
            self.erro(no.linha, f"Variável '{no.nome}' não declarada")
        elif simbolo.categoria != 'variavel':
            self.erro(no.linha,
                      f"'{no.nome}' é {self._descricao(simbolo.categoria)} "
                      f"e não pode receber atribuição")
        else:
            destino = simbolo.tipo

        # a expressão é analisada antes de marcar a variável como atribuída,
        # para que "x := x + 1" com x sem valor gere o aviso corretamente
        origem = self.expressao(no.expr)

        if (destino != ERRO and origem != ERRO
                and not self._compativel_atribuicao(destino, origem)):
            self.erro(no.linha,
                      f"Tipos incompatíveis na atribuição: '{no.nome}' é "
                      f"{destino}, mas a expressão é {origem}")

        if simbolo is not None and simbolo.categoria == 'variavel':
            simbolo.atribuido = True

    def chamada(self, no):
        simbolo = self.tabela.buscar(no.nome)

        if simbolo is None:
            self.erro(no.linha, f"Procedimento '{no.nome}' não declarado")
            for arg in no.args:
                self.expressao(arg)
            return

        if simbolo.categoria != 'procedimento':
            self.erro(no.linha,
                      f"'{no.nome}' é {self._descricao(simbolo.categoria)}, "
                      f"não um procedimento")
            for arg in no.args:
                self.expressao(arg)
            return

        nome = no.nome.lower()

        if nome in ('read', 'readln'):
            if nome == 'read' and not no.args:
                self.erro(no.linha, "'read' exige ao menos um argumento")

            for arg in no.args:
                self._argumento_leitura(nome, arg)
        else:
            for arg in no.args:
                self.expressao(arg)

    def _argumento_leitura(self, proc, arg):
        if not isinstance(arg, Var):
            self.expressao(arg)
            self.erro(arg.linha, f"'{proc}' só aceita variáveis como argumento")
            return

        simbolo = self.tabela.buscar(arg.nome)

        if simbolo is None:
            self.erro(arg.linha, f"Variável '{arg.nome}' não declarada")
        elif simbolo.categoria != 'variavel':
            self.erro(arg.linha,
                      f"'{proc}' espera uma variável, mas '{arg.nome}' é "
                      f"{self._descricao(simbolo.categoria)}")
        else:
            if simbolo.tipo == 'boolean':
                self.erro(arg.linha,
                          f"Não é possível ler um valor boolean em '{arg.nome}'")
            simbolo.atribuido = True

    # --- expressões (retornam o tipo da expressão) ---------------------

    def expressao(self, no):
        if isinstance(no, Literal):
            return no.tipo

        if isinstance(no, Var):
            return self.variavel(no)

        if isinstance(no, Unario):
            return self.unario(no)

        if isinstance(no, BinOp):
            return self.binario(no)

        return ERRO

    def variavel(self, no):
        simbolo = self.tabela.buscar(no.nome)

        if simbolo is None:
            self.erro(no.linha, f"Variável '{no.nome}' não declarada")
            return ERRO

        if simbolo.categoria in ('variavel', 'constante'):
            simbolo.lido = True

            if (simbolo.categoria == 'variavel' and not simbolo.atribuido
                    and not simbolo.avisou_init):
                simbolo.avisou_init = True
                self.aviso(no.linha,
                           f"Variável '{no.nome}' pode ser usada sem ter "
                           f"sido inicializada")

            return simbolo.tipo

        self.erro(no.linha,
                  f"'{no.nome}' é {self._descricao(simbolo.categoria)} "
                  f"e não pode ser usado como valor")
        return ERRO

    def unario(self, no):
        tipo = self.expressao(no.operando)

        if tipo == ERRO:
            return ERRO

        if no.op == 'not':
            if tipo == 'boolean':
                return 'boolean'
            self.erro(no.linha, f"O operador 'not' exige boolean, mas recebeu {tipo}")
            return ERRO

        # '+' ou '-' unários
        if tipo in NUMERICOS:
            return tipo

        self.erro(no.linha,
                  f"O operador unário '{no.op}' exige operando numérico, "
                  f"mas recebeu {tipo}")
        return ERRO

    def binario(self, no):
        te = self.expressao(no.esq)
        td = self.expressao(no.dir)
        op = no.op.lower()

        # divisão por zero literal
        if (op in ('/', 'div', 'mod') and isinstance(no.dir, Literal)
                and no.dir.tipo in NUMERICOS and no.dir.valor == 0):
            self.erro(no.linha, f"Divisão por zero com o operador '{op}'")

        operandos_com_erro = ERRO in (te, td)

        def invalido():
            self.erro(no.linha,
                      f"O operador '{op}' não é aplicável a {te} e {td}")
            return ERRO

        # aritméticos: + - *
        if op in ('+', '-', '*'):
            if operandos_com_erro:
                return ERRO
            if te in NUMERICOS and td in NUMERICOS:
                return 'real' if 'real' in (te, td) else 'integer'
            if op == '+' and te in TEXTO and td in TEXTO:
                return 'string'                     # concatenação
            return invalido()

        # divisão real: sempre resulta em real
        if op == '/':
            if operandos_com_erro:
                return ERRO
            if te in NUMERICOS and td in NUMERICOS:
                return 'real'
            return invalido()

        # divisão inteira e resto: só inteiros
        if op in ('div', 'mod'):
            if operandos_com_erro:
                return ERRO
            if te == 'integer' and td == 'integer':
                return 'integer'
            return invalido()

        # lógicos: and / or
        if op in ('and', 'or'):
            if operandos_com_erro:
                return ERRO
            if te == 'boolean' and td == 'boolean':
                return 'boolean'
            return invalido()

        # relacionais: sempre resultam em boolean
        if operandos_com_erro:
            return 'boolean'

        compativel = (
            (te in NUMERICOS and td in NUMERICOS)
            or (te in TEXTO and td in TEXTO)
            or te == td
        )
        if not compativel:
            self.erro(no.linha, f"Não é possível comparar {te} com {td} usando '{op}'")

        return 'boolean'

    # --- relatório -----------------------------------------------------

    def relatorio(self):
        if self.escopo_programa is not None:
            nome_escopo, tabela = self.escopo_programa
            print(f"\n--- Tabela de símbolos (escopo '{nome_escopo}') ---")
            print(f"{'Nome':<14}{'Categoria':<12}{'Tipo':<10}"
                  f"{'Linha':<7}{'Lido':<6}{'Atribuído'}")

            for s in sorted(tabela.values(), key=lambda s: s.linha):
                print(f"{s.nome:<14}{s.categoria:<12}{(s.tipo or '-'):<10}"
                      f"{s.linha:<7}{('sim' if s.lido else 'não'):<6}"
                      f"{'sim' if s.atribuido else 'não'}")

        if self.avisos:
            print("\n--- Avisos ---")
            for linha, msg in sorted(self.avisos):
                print(f"[AVISO] Linha {linha}: {msg}")

        if self.erros:
            print("\n--- Erros semânticos ---")
            for linha, msg in sorted(self.erros):
                print(f"[ERRO]  Linha {linha}: {msg}")
            print(f"\n{len(self.erros)} erro(s) semântico(s) encontrado(s).")
        else:
            print("\n[OK] Análise semântica concluída sem erros.")


# 4. EXEMPLOS

def imprimir_ast(no, nivel=0):
    pad = '  ' * nivel

    if isinstance(no, list):
        for item in no:
            imprimir_ast(item, nivel)
        return

    if not is_dataclass(no):
        return

    simples, filhos = [], []
    for campo in fields(no):
        if campo.name == 'linha':
            continue

        valor = getattr(no, campo.name)
        if is_dataclass(valor) or (
                isinstance(valor, list) and valor
                and all(is_dataclass(v) for v in valor)):
            filhos.append((campo.name, valor))
        else:
            simples.append(f"{campo.name}={valor!r}")

    print(f"{pad}{type(no).__name__}({', '.join(simples)})")
    for nome, valor in filhos:
        print(f"{pad}  .{nome}:")
        imprimir_ast(valor, nivel + 2)


def compilar(codigo, titulo='', mostrar_tokens=False, mostrar_ast=False):
    print('=' * 70)
    print(titulo)
    print('=' * 70)

    # 1. léxico
    tokens = AnalisadorLexico(trn, res).analisar(codigo)

    erros_lexicos = [t for t in tokens if t[0] == 'ERRO']
    if erros_lexicos:
        for _, valor, linha in erros_lexicos:
            if len(valor) == 1:
                print(f"Erro léxico na linha {linha}: caractere inválido '{valor}'")
            else:
                print(f"Erro léxico na linha {linha}: {valor}")
        return False

    if mostrar_tokens:
        for tipo, valor, linha in tokens:
            print(f"Linha {linha:<3} | {tipo:<20} | {valor}")
        print()

    print('[OK] Análise léxica concluída')

    # 2. sintático
    try:
        arvore = AnalisadorSintatico(tokens).analisar()
    except ErroSintatico as e:
        print(e)
        return False

    print('[OK] Análise sintática concluída')

    if mostrar_ast:
        print('\n--- AST ---')
        imprimir_ast(arvore)

    # 3. semântico
    semantico = AnalisadorSemantico()
    semantico.analisar(arvore)
    semantico.relatorio()

    return not semantico.erros


EXEMPLO_VALIDO = """\
program exemplo;

var
    x, y: integer;
    media: real;
    ok: boolean;

begin
    x := 10;
    y := x + 20;
    media := (x + y) / 2;
    ok := media > 15.5;

    if y > 20 then
        y := y - 1;

    while x < y do
        x := x + 1;

    if ok then
        writeln('media = ', media)
    else
        writeln('fim');
end.
"""

EXEMPLO_COM_ERROS = """\
program erros;

var
    a, b: integer;
    a: real;               { redeclaracao de a }
    nome: string;
    flag: boolean;
    z: inteiro;            { tipo desconhecido }
    sobra: integer;        { nunca usada }
    soescreve: integer;    { recebe valor mas nunca e lida }
    semvalor: integer;

begin
    a := 5;
    c := a + 1;                  { c nao declarada }
    b := 3.14;                   { real em integer }
    nome := a;                   { integer em string }
    flag := a + 1;               { integer em boolean }
    if a then b := 1;            { condicao nao booleana }
    while b + 1 do a := a - 1;   { condicao nao booleana }
    a := a div 0;                { divisao por zero }
    b := 'x' * 2;                { char * integer }
    flag := not a;               { not em integer }
    writeln(a, b);
    leia(a);                     { procedimento inexistente }
    read(5);                     { argumento nao e variavel }
    flag := a and b;             { and exige boolean }
    a := a mod 2.5;              { mod exige inteiros }
    soescreve := 1;
    a := semvalor + 1;           { uso sem inicializacao }
    erros := 3;                  { nome do programa }
end.
"""


def main():
    argumentos = [a for a in sys.argv[1:] if not a.startswith('--')]
    mostrar_tokens = '--tokens' in sys.argv
    mostrar_ast = '--ast' in sys.argv

    if argumentos:
        with open(argumentos[0], encoding='utf-8') as arquivo:
            codigo = arquivo.read()

        ok = compilar(codigo, argumentos[0], mostrar_tokens, mostrar_ast)
        sys.exit(0 if ok else 1)

    compilar(EXEMPLO_VALIDO, 'Exemplo 1: programa correto',
             mostrar_tokens, mostrar_ast)
    print()
    compilar(EXEMPLO_COM_ERROS, 'Exemplo 2: programa com erros semânticos',
             mostrar_tokens, mostrar_ast)


if __name__ == '__main__':
    main()
