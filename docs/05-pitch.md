# Pitch (3 minutos) — Lia, assistente de análise de dados

## Roteiro

### 1. O Problema (30 seg)
Quem está aprendendo análise de dados trava sempre nas mesmas dúvidas: valores ausentes, JOIN, qual métrica olhar quando a classe é rara. A busca em fóruns demora e o chat genérico pode inventar um comando que não roda — e o iniciante não tem como saber.

### 2. A Solução (1 min)
A Lia é um assistente virtual com escopo fechado e base própria: 12 temas revisados de pandas, SQL, visualização, preparação de dados e métricas de ML. Ela recupera o tema certo por TF-IDF + similaridade de cosseno, responde curto e prático, indica o próximo passo e cita a fonte. E o principal: se a confiança ficar abaixo do limiar, ela admite que não sabe em vez de inventar. Roda com a biblioteca padrão do Python, sem chave de API e sem custo.

### 3. Demonstração (1 min)
```bash
cd src
python assistente.py --demo   # 3 perguntas no escopo + 1 fora (recusa)
python avaliar.py             # métricas com 14 perguntas rotuladas
```
Mostrar: uma dúvida de pandas respondida com fonte e confiança, uma de métricas, e a pergunta fora do escopo sendo recusada.

### 4. Diferencial e Impacto (30 seg)
O diferencial é a honestidade mensurável: avaliação reproduzível com 83,3% de acurácia de recuperação, 100% de cobertura no escopo e 100% de recusa fora dele — incluindo os dois erros documentados e a correção planejada. É um assistente que um estudante pode usar sem medo de aprender o comando errado, e que evolui naturalmente para embeddings + LLM com RAG mantendo fonte e limiar de recusa.

---

## Checklist do Pitch

- [x] Duração máxima de 3 minutos
- [x] Problema claramente definido
- [x] Solução demonstrada na prática (`--demo` + `avaliar.py`)
- [x] Diferencial explicado
