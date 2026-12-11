-- criação das tabelas (as mesmas do database.py)
PRAGMA foreign_keys = ON;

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

-- alunos com "Ana" no nome (LIKE)
SELECT * FROM alunos WHERE nome LIKE '%Ana%';

-- atividades de segunda-feira (WHERE)
SELECT * FROM atividades WHERE dia_semana = 'Segunda';

-- alunos do mais novo pro mais antigo (ORDER BY)
SELECT * FROM alunos ORDER BY data_matricula DESC;

-- mensalidades pendentes
SELECT a.nome, m.mes, m.valor
FROM mensalidades m
JOIN alunos a ON a.id = m.aluno_id
WHERE m.pago = 0;

-- total recebido, média, menor e maior mensalidade (agregações)
SELECT SUM(valor) AS recebido FROM mensalidades WHERE pago = 1;
SELECT AVG(valor) AS media FROM mensalidades;
SELECT MIN(valor) AS menor, MAX(valor) AS maior FROM mensalidades;

-- presenças com nome do aluno e da atividade (JOIN)
SELECT f.data, a.nome AS aluno, at.nome AS atividade, at.instrutor
FROM frequencias f
JOIN alunos a ON a.id = f.aluno_id
JOIN atividades at ON at.id = f.atividade_id
ORDER BY f.data DESC;

-- quantidade de presenças por atividade (GROUP BY)
SELECT at.nome, COUNT(*) AS presencas
FROM frequencias f
JOIN atividades at ON at.id = f.atividade_id
GROUP BY at.nome
ORDER BY presencas DESC;

-- quantidade de presenças por aluno
SELECT a.nome, COUNT(*) AS presencas
FROM frequencias f
JOIN alunos a ON a.id = f.aluno_id
GROUP BY a.nome
ORDER BY presencas DESC;
