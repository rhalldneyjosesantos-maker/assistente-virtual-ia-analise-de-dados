# Lia — Assistente Virtual de Análise de Dados com IA

Projeto final do bootcamp **Accenture - Python para Análise e Automação de Dados** (DIO), a partir do fork do repositório base do desafio "Construa seu Assistente Virtual com Inteligência Artificial".

A **Lia** responde dúvidas de quem está aprendendo análise de dados — pandas, SQL, visualização, preparação de dados e métricas de machine learning — a partir de uma base de conhecimento própria e revisada. Ela recupera o tema mais relevante por **TF-IDF + similaridade de cosseno**, responde de forma curta e prática, indica um próximo passo e cita a fonte. Se a confiança ficar abaixo do limiar, ela **admite que não sabe** em vez de inventar. Roda só com a biblioteca padrão do Python: sem chave de API, sem custo, sem rede.

## Como executar

```bash
cd src
python assistente.py --demo        # demonstração com 4 perguntas
python assistente.py               # conversa interativa (digite 'sair')
python assistente.py --pergunta "Como trato valores ausentes no pandas?"
python avaliar.py                  # avaliação com 14 perguntas rotuladas
```

## Exemplo

```text
Você: Qual a diferença entre recall e precisão?
Lia: Precisão é, dos alertas gerados, quantos estavam certos. Recall é, dos
casos reais positivos, quantos foram capturados. Se perder um caso custa mais
que um alerta falso, priorize recall; se a fila de revisão é pequena,
priorize precisão.
Próximo passo: Montar a matriz de confusão para ver os erros em números absolutos.
Fonte na base: data/base_conhecimento.json#metricas-classificacao (confiança 0,41)
```

Pergunta fora do escopo ("Qual é a capital da França?") é recusada com a lista de temas cobertos — nada é inventado fora da base.

## Resultados da avaliação

14 perguntas rotuladas (12 no escopo, 2 fora), reproduzível com `python avaliar.py`:

- **Acurácia de recuperação: 83,3%** (10 de 12 temas certos)
- **Cobertura no escopo: 100%**
- **Acerto de recusa fora do escopo: 100%**

Os dois erros estão documentados com a correção planejada em [`docs/04-metricas.md`](docs/04-metricas.md).

## Estrutura

```text
├── data/
│   └── base_conhecimento.json   # 12 temas (palavras-chave, resposta, fonte)
├── docs/
│   ├── 01-documentacao-agente.md
│   ├── 02-base-conhecimento.md
│   ├── 03-prompts.md
│   ├── 04-metricas.md
│   └── 05-pitch.md
└── src/
    ├── assistente.py            # aplicação (CLI, --demo, --pergunta)
    └── avaliar.py               # avaliação com perguntas rotuladas
```

## O que foi adaptado do repositório base

O contexto financeiro do template foi substituído por análise de dados: base de conhecimento construída do zero para o domínio, aplicação funcional em Python puro (os dados financeiros mockados do fork não são usados), documentação completa nos cinco arquivos de `docs/` e avaliação com métricas próprias. Evolução natural: embeddings + LLM com RAG, mantendo citação de fonte e limiar de recusa.
