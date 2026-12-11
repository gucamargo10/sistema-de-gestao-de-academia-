from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

from database import conectar


def mostrar_analise():
    """Exibe os indicadores e gera imagens PNG dos gráficos da academia."""
    conn = conectar()
    try:
        freq = pd.read_sql_query("""
            SELECT f.data, a.nome AS aluno, at.nome AS atividade
            FROM frequencias f
            JOIN alunos a ON a.id = f.aluno_id
            JOIN atividades at ON at.id = f.atividade_id
        """, conn)

        mens = pd.read_sql_query("""
            SELECT a.nome AS aluno, m.mes, m.valor, m.pago
            FROM mensalidades m
            JOIN alunos a ON a.id = m.aluno_id
        """, conn)
    finally:
        conn.close()

    if not mens.empty:
        recebido = mens.loc[mens["pago"] == 1, "valor"].sum()
        pendente = mens.loc[mens["pago"] == 0, "valor"].sum()
        inadimplentes = mens.loc[mens["pago"] == 0, "aluno"].drop_duplicates().tolist()
        print(f"\nMensalidades recebidas: R$ {recebido:.2f}")
        print(f"Mensalidades pendentes: R$ {pendente:.2f}")
        print("Alunos com mensalidade pendente:", ", ".join(inadimplentes) or "nenhum")

    if freq.empty:
        print("\nNenhuma frequência registrada. Cadastre presenças antes de gerar os gráficos.")
        return

    print(f"\nTotal de presenças: {len(freq)}")
    por_atividade = freq["atividade"].value_counts()
    por_aluno = freq["aluno"].value_counts()
    print("Atividade mais frequentada:", por_atividade.index[0])
    print("Aluno mais assíduo:", por_aluno.index[0])
    print("Média de presenças por aluno:", round(por_aluno.mean(), 1))

    # Cria a pasta graficos ao lado dos arquivos .py.
    pasta_graficos = Path(__file__).resolve().parent / "graficos"
    pasta_graficos.mkdir(exist_ok=True)

    # Gera uma imagem única contendo os dois gráficos.
    fig, eixos = plt.subplots(1, 2, figsize=(13, 5))

    por_atividade.sort_values(ascending=False).plot(
        kind="bar", ax=eixos[0], title="Presenças por atividade",
        color="steelblue", rot=30
    )
    por_aluno.sort_values(ascending=False).plot(
        kind="bar", ax=eixos[1], title="Presenças por aluno",
        color="seagreen", rot=30
    )

    eixos[0].set_xlabel("Atividade")
    eixos[0].set_ylabel("Quantidade de presenças")
    eixos[1].set_xlabel("Aluno")
    eixos[1].set_ylabel("Quantidade de presenças")

    for eixo in eixos:
        eixo.grid(axis="y", linestyle="--", alpha=0.35)
        eixo.set_axisbelow(True)
        eixo.tick_params(axis="x", labelrotation=30)

    fig.suptitle("Relatório de frequência da academia", fontsize=15)
    fig.tight_layout()

    arquivo_imagem = pasta_graficos / "relatorio_graficos.png"
    fig.savefig(arquivo_imagem, dpi=150, bbox_inches="tight")

    # Também salva cada gráfico em um arquivo separado.
    fig_atividade, ax1 = plt.subplots(figsize=(8, 5))
    por_atividade.sort_values(ascending=False).plot(
        kind="bar", ax=ax1, title="Presenças por atividade",
        color="steelblue", rot=30
    )
    ax1.set_xlabel("Atividade")
    ax1.set_ylabel("Quantidade de presenças")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    fig_atividade.tight_layout()
    fig_atividade.savefig(pasta_graficos / "presencas_por_atividade.png",
                          dpi=150, bbox_inches="tight")
    plt.close(fig_atividade)

    fig_aluno, ax2 = plt.subplots(figsize=(8, 5))
    por_aluno.sort_values(ascending=False).plot(
        kind="bar", ax=ax2, title="Presenças por aluno",
        color="seagreen", rot=30
    )
    ax2.set_xlabel("Aluno")
    ax2.set_ylabel("Quantidade de presenças")
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    fig_aluno.tight_layout()
    fig_aluno.savefig(pasta_graficos / "presencas_por_aluno.png",
                      dpi=150, bbox_inches="tight")
    plt.close(fig_aluno)

    print("\nIMAGENS DOS GRÁFICOS GERADAS COM SUCESSO!")
    print("Pasta:", pasta_graficos)
    print("Arquivos: relatorio_graficos.png, presencas_por_atividade.png e presencas_por_aluno.png")

    # Abre a imagem na janela do Matplotlib quando o ambiente gráfico está disponível.
    plt.show(block=True)
    plt.close(fig)
