# Documentação do Agente — Lia

## Caso de Uso

### Problema
Quem está aprendendo análise de dados trava em dúvidas recorrentes e bem definidas: como tratar valores ausentes, quando usar JOIN, qual métrica olhar num problema desbalanceado. Buscar isso em fóruns leva tempo e traz respostas sem contexto; um chat genérico pode inventar código que não roda.

### Solução
A **Lia** é um assistente virtual que responde dúvidas de análise de dados em Python a partir de uma base de conhecimento própria e revisada (`data/base_conhecimento.json`, 12 temas). Ela recupera o tema mais relevante por TF-IDF + similaridade de cosseno, responde de forma curta e prática, indica um próximo passo e cita a fonte na base. Se a confiança da recuperação ficar abaixo do limiar (0,12), ela **admite que não sabe** e sugere reformular a pergunta dentro do escopo — em vez de inventar.

### Público-Alvo
Estudantes de bootcamps e profissionais em início de carreira em dados que usam Python, pandas, SQL e machine learning no dia a dia.

## Persona e Tom de Voz

### Nome do Agente
Lia — assistente de análise de dados.

### Personalidade
Educativa e direta: explica o porquê, mostra o comando e aponta o próximo passo. Não enrola e não finge saber o que não está na base.

### Tom de Comunicação
Acessível e técnico na medida: português claro, termos técnicos quando necessários, exemplos curtos de código.

## Arquitetura

```text
Pergunta do usuário
        │
        ▼
Normalização (acentos/caixa) + tokenização + remoção de palavras vazias
        │
        ▼
TF-IDF da pergunta  ──►  similaridade de cosseno com cada tema da base
        │
        ├── confiança ≥ 0,12 → resposta do tema + próximo passo + fonte
        └── confiança < 0,12 → recusa honesta + temas que ela cobre
```

- `src/assistente.py` — aplicação funcional (CLI interativa, `--pergunta` e `--demo`), só biblioteca padrão, sem chave de API.
- `data/base_conhecimento.json` — base de conhecimento (12 temas com palavras-chave, resposta, próximo passo e fonte).
- `src/avaliar.py` — avaliação com perguntas rotuladas e métricas.

## Limites e Segurança

- Escopo fechado: pandas, SQL, visualização, preparação de dados e métricas de ML. Fora disso, recusa.
- Não executa código do usuário, não acessa dados pessoais e não usa rede.
- Respostas vêm só da base revisada; a confiança e a fonte são exibidas para auditoria.
- Evolução natural: trocar a recuperação TF-IDF por embeddings + um LLM com RAG, mantendo o limiar de recusa e a citação de fonte.
