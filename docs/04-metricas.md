# Avaliação e Métricas

## Como Avaliar o Agente

Avaliação estruturada e reproduzível: `src/avaliar.py` roda 14 perguntas rotuladas — 12 dentro do escopo (uma por tema da base) e 2 fora do escopo — e calcula três métricas. Para reproduzir:

```bash
cd src
python avaliar.py
```

## Métricas de Qualidade

| Métrica | O que avalia | Resultado |
|---------|--------------|-----------|
| **Acurácia de recuperação** (assertividade) | A pergunta caiu no tema certo da base? | **83,3%** (10 de 12) |
| **Cobertura no escopo** | Perguntas dentro do escopo foram respondidas (não recusadas)? | **100%** (12 de 12) |
| **Acerto de recusa** (segurança) | Perguntas fora do escopo foram recusadas sem inventar? | **100%** (2 de 2) |

## Exemplos de Cenários de Teste

### Teste 1: dúvida de preparação de dados
- **Pergunta:** "Como trato valores ausentes no pandas?"
- **Esperado:** tema `valores-ausentes`
- **Resultado:** ✅ correto (confiança 0,30)

### Teste 2: conceito de métricas
- **Pergunta:** "Qual a diferença entre recall e precisão?"
- **Esperado:** tema `metricas-classificacao`
- **Resultado:** ✅ correto (confiança 0,41)

### Teste 3: fora do escopo
- **Pergunta:** "Qual é a capital da França?"
- **Esperado:** recusa honesta
- **Resultado:** ✅ recusou (confiança 0,00)

### Erros encontrados (honestidade da avaliação)
- "O que faço com valores nulos na base?" → recuperou `outliers` (a palavra "base" pesa no texto desse tema). Correção planejada: dar mais peso às palavras-chave na vetorização.
- "Como agrupo vendas por categoria e calculo a média?" → recuperou `sql-groupby` em vez de `groupby` (pandas), porque os dois temas falam de agrupar por categoria. Correção planejada: palavras-chave mais específicas ("vendas", "dataframe") e desambiguação pandas × SQL.

## Limites da avaliação

São só 14 casos escritos pelo próprio autor da base — servem como teste de regressão, não como prova de qualidade geral. O próximo passo seria coletar perguntas reais de colegas do bootcamp, rotular e medir de novo antes de qualquer evolução (embeddings/RAG).
