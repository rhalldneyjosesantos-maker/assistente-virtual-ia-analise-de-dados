"""Avaliação do assistente Lia com perguntas rotuladas.

Métricas: acurácia de recuperação (tema certo no topo), cobertura
(fração de perguntas dentro do escopo que foram respondidas) e
acerto de recusa (perguntas fora do escopo que foram recusadas).
"""
from assistente import Assistente

CASOS = [
    ("Como carrego um arquivo CSV no pandas?", "pandas-leitura"),
    ("O que faço com valores nulos na base?", "valores-ausentes"),
    ("Como agrupo vendas por categoria e calculo a média?", "groupby"),
    ("Qual a diferença entre INNER JOIN e LEFT JOIN?", "sql-join"),
    ("Quando uso HAVING em vez de WHERE?", "sql-groupby"),
    ("Que gráfico uso para evolução no tempo?", "visualizacao"),
    ("Como detecto outliers com boxplot?", "outliers"),
    ("Por que separar treino e teste com stratify?", "train-test"),
    ("Minha classe de fraude é rara, o que muda na avaliação?", "desbalanceamento"),
    ("Qual a diferença entre precisão e recall?", "metricas-classificacao"),
    ("MAE ou RMSE para avaliar regressão?", "metricas-regressao"),
    ("Para que serve um Pipeline com GridSearchCV?", "pipeline"),
    ("Qual é a capital da França?", None),
    ("Me passa uma receita de bolo de cenoura?", None),
]


def avaliar() -> dict:
    assistente = Assistente()
    dentro = [c for c in CASOS if c[1] is not None]
    fora = [c for c in CASOS if c[1] is None]
    acertos = respondidas = recusas_certas = 0
    detalhes = []
    for pergunta, esperado in CASOS:
        resultado = assistente.responder(pergunta)
        if esperado is None:
            ok = not resultado["respondeu"]
            recusas_certas += ok
        else:
            respondidas += resultado["respondeu"]
            ok = resultado.get("id") == esperado
            acertos += ok
        detalhes.append((pergunta, esperado, resultado.get("id"),
                         resultado["confianca"], ok))
    return {
        "detalhes": detalhes,
        "acuracia_recuperacao": acertos / len(dentro),
        "cobertura": respondidas / len(dentro),
        "acerto_recusa": recusas_certas / len(fora),
    }


if __name__ == "__main__":
    relatorio = avaliar()
    for pergunta, esperado, obtido, confianca, ok in relatorio["detalhes"]:
        marca = "OK " if ok else "ERRO"
        print(f"[{marca}] esperado={esperado} obtido={obtido} "
              f"confiança={confianca:.2f} | {pergunta}")
    print(f"\nAcurácia de recuperação: {relatorio['acuracia_recuperacao']:.1%}")
    print(f"Cobertura no escopo:      {relatorio['cobertura']:.1%}")
    print(f"Acerto de recusa:         {relatorio['acerto_recusa']:.1%}")
