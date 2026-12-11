import sqlite3
from datetime import date, timedelta

def conectar():
    conn = sqlite3.connect("academia.db")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def criar_tabelas():
    conn = conectar()
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS alunos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        cpf TEXT UNIQUE,
        email TEXT,
        telefone TEXT,
        data_matricula TEXT NOT NULL DEFAULT (date('now','localtime'))
    );
    CREATE TABLE IF NOT EXISTS atividades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        instrutor TEXT,
        dia_semana TEXT,
        horario TEXT
    );
    CREATE TABLE IF NOT EXISTS frequencias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        aluno_id INTEGER NOT NULL,
        atividade_id INTEGER NOT NULL,
        data TEXT NOT NULL DEFAULT (date('now','localtime')),
        UNIQUE (aluno_id, atividade_id, data),
        FOREIGN KEY (aluno_id) REFERENCES alunos(id) ON DELETE CASCADE,
        FOREIGN KEY (atividade_id) REFERENCES atividades(id) ON DELETE CASCADE
    );
    CREATE TABLE IF NOT EXISTS mensalidades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        aluno_id INTEGER NOT NULL,
        mes TEXT NOT NULL,
        valor REAL NOT NULL CHECK(valor > 0),
        pago INTEGER NOT NULL DEFAULT 0,
        data_pagamento TEXT,
        UNIQUE (aluno_id, mes),
        FOREIGN KEY (aluno_id) REFERENCES alunos(id) ON DELETE CASCADE
    );
    """)
    conn.commit()
    conn.close()

def inserir_dados_teste():
    conn = conectar()
    # só insere se o banco estiver vazio
    if conn.execute("SELECT COUNT(*) FROM alunos").fetchone()[0] > 0:
        conn.close()
        return

    conn.executemany("INSERT INTO alunos (nome, cpf, email, telefone) VALUES (?, ?, ?, ?)",
        [("Ana Souza", "11111111111", "ana@email.com", "41999990001"),
         ("Bruno Lima", "22222222222", "bruno@email.com", "41999990002"),
         ("Carla Mendes", "33333333333", "carla@email.com", "41999990003"),
         ("Diego Alves", "44444444444", "diego@email.com", "41999990004")])
    conn.executemany("INSERT INTO atividades (nome, instrutor, dia_semana, horario) VALUES (?, ?, ?, ?)",
        [("Musculação", "Marcos", "Segunda", "07:00"),
         ("Spinning", "Fernanda", "Quarta", "18:30"),
         ("Yoga", "Paula", "Sexta", "19:00")])

    # presenças nos últimos dias: (aluno, atividade, dias atrás)
    hoje = date.today()
    presencas = [(1, 1, 1), (1, 1, 3), (1, 2, 4), (1, 3, 6),
                 (2, 1, 1), (2, 1, 2), (2, 1, 5),
                 (3, 2, 2), (3, 3, 4),
                 (4, 1, 7)]
    for aluno, atividade, dias in presencas:
        conn.execute("INSERT INTO frequencias (aluno_id, atividade_id, data) VALUES (?, ?, ?)",
                     (aluno, atividade, str(hoje - timedelta(days=dias))))

    mes = hoje.strftime("%Y-%m")
    conn.executemany("INSERT INTO mensalidades (aluno_id, mes, valor, pago, data_pagamento) VALUES (?, ?, ?, ?, ?)",
        [(1, mes, 99.90, 1, str(hoje)),
         (2, mes, 99.90, 1, str(hoje)),
         (3, mes, 99.90, 0, None),
         (4, mes, 99.90, 0, None)])
    conn.commit()
    conn.close()
