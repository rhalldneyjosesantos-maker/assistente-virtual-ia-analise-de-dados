# Base de Conhecimento

## Dados Utilizados

| Arquivo | Formato | Utilização no Agente |
|---------|---------|----------------------|
| `data/base_conhecimento.json` | JSON | 12 temas de análise de dados com palavras-chave, resposta, próximo passo e fonte; é a única fonte das respostas da Lia |

Os arquivos financeiros mockados do repositório base (`transacoes.csv`, `perfil_investidor.json` etc.) **não** são usados: o contexto escolhido foi análise de dados, então a base foi construída do zero para esse domínio.

## Estrutura de cada tema

```json
{
  "id": "valores-ausentes",
  "titulo": "Tratar valores ausentes",
  "palavras_chave": ["ausentes", "nulos", "nan", "fillna"],
  "resposta": "...",
  "proximo_passo": "...",
  "fonte": "data/base_conhecimento.json#valores-ausentes"
}
```

Temas cobertos: leitura com pandas, valores ausentes, groupby, JOIN, WHERE/GROUP BY/HAVING, escolha de gráfico, outliers, treino/teste, desbalanceamento, métricas de classificação, métricas de regressão e Pipeline/GridSearchCV.

## Estratégia de Integração

### Como os dados são carregados?
Na inicialização, `src/assistente.py` lê o JSON, monta um documento por tema (título + palavras-chave + resposta) e pré-calcula os vetores TF-IDF de todos os temas.

### Como os dados são usados na resposta?
Consulta dinâmica, sem prompt de LLM: a pergunta é normalizada (acentos e caixa removidos), tokenizada e vetorizada em TF-IDF; a similaridade de cosseno com cada tema define o ranking. Acima do limiar de confiança (0,12), a Lia responde com o texto do tema, o próximo passo e a fonte. Abaixo do limiar, ela recusa e lista os temas que cobre — nenhuma resposta é gerada fora da base.

## Adaptações e Qualidade

- Palavras-chave incluem sinônimos que um iniciante usaria ("nulos", "faltantes", "fraude", "raro").
- Cada resposta foi escrita para ser curta, prática e com um comando ou critério de decisão.
- A avaliação em `src/avaliar.py` mede se a pergunta cai no tema certo e se perguntas fora do escopo são recusadas (resultados em `docs/04-metricas.md`).
