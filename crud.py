from datetime import date
from database import conectar

def executar(sql, params=()):
    conn = conectar()
    try:
        cur = conn.execute(sql, params)
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()  # fecha mesmo se der erro, senão o banco fica travado

def consultar(sql, params=()):
    conn = conectar()
    dados = conn.execute(sql, params).fetchall()
    conn.close()
    return dados

# alunos
def cadastrar_aluno(nome, cpf, email, telefone):
    if nome == "":
        raise ValueError("o nome é obrigatório")
    executar("INSERT INTO alunos (nome, cpf, email, telefone) VALUES (?, ?, ?, ?)",
             (nome, cpf, email, telefone))

def listar_alunos():
    return consultar("SELECT * FROM alunos")

def buscar_aluno_nome(nome):
    return consultar("SELECT * FROM alunos WHERE nome LIKE ?", (f"%{nome}%",))

def atualizar_aluno(id, nome, cpf, email, telefone):
    return executar("UPDATE alunos SET nome=?, cpf=?, email=?, telefone=? WHERE id=?",
                    (nome, cpf, email, telefone, id))

def excluir_aluno(id):
    return executar("DELETE FROM alunos WHERE id=?", (id,))

# atividades
def cadastrar_atividade(nome, instrutor, dia_semana, horario):
    executar("INSERT INTO atividades (nome, instrutor, dia_semana, horario) VALUES (?, ?, ?, ?)",
             (nome, instrutor, dia_semana, horario))

def listar_atividades():
    return consultar("SELECT * FROM atividades")

def atualizar_atividade(id, nome, instrutor, dia_semana, horario):
    return executar("UPDATE atividades SET nome=?, instrutor=?, dia_semana=?, horario=? WHERE id=?",
                    (nome, instrutor, dia_semana, horario, id))

def excluir_atividade(id):
    return executar("DELETE FROM atividades WHERE id=?", (id,))

# frequência
def registrar_frequencia(aluno_id, atividade_id):
    if not consultar("SELECT id FROM alunos WHERE id=?", (aluno_id,)):
        raise ValueError("aluno não encontrado")
    if not consultar("SELECT id FROM atividades WHERE id=?", (atividade_id,)):
        raise ValueError("atividade não encontrada")
    try:
        executar("INSERT INTO frequencias (aluno_id, atividade_id) VALUES (?, ?)",
                 (aluno_id, atividade_id))
    except Exception:
        raise ValueError("essa presença já foi registrada hoje")

def consultar_frequencias():
    return consultar("""
        SELECT f.id, f.data, a.nome, at.nome, at.instrutor
        FROM frequencias f
        JOIN alunos a ON a.id = f.aluno_id
        JOIN atividades at ON at.id = f.atividade_id
        ORDER BY f.data DESC
    """)

# mensalidades
def lancar_mensalidade(aluno_id, mes, valor):
    if not consultar("SELECT id FROM alunos WHERE id=?", (aluno_id,)):
        raise ValueError("aluno não encontrado")
    try:
        executar("INSERT INTO mensalidades (aluno_id, mes, valor) VALUES (?, ?, ?)",
                 (aluno_id, mes, valor))
    except Exception:
        raise ValueError("já existe mensalidade desse aluno nesse mês")

def pagar_mensalidade(id):
    return executar("UPDATE mensalidades SET pago=1, data_pagamento=? WHERE id=? AND pago=0",
                    (str(date.today()), id))

def consultar_mensalidades():
    return consultar("""
        SELECT m.id, a.nome, m.mes, m.valor,
               CASE WHEN m.pago = 1 THEN 'Pago em ' || m.data_pagamento ELSE 'Pendente' END
        FROM mensalidades m
        JOIN alunos a ON a.id = m.aluno_id
        ORDER BY m.mes DESC, a.nome
    """)
