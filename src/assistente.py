"""Lia: assistente virtual de dúvidas de análise de dados.

Protótipo sem chave de API: recupera a resposta mais relevante de uma base
de conhecimento local usando TF-IDF + similaridade de cosseno implementados
com a biblioteca padrão. Se a confiança ficar abaixo do limiar, o assistente
diz que não tem informação suficiente em vez de inventar uma resposta.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import unicodedata
from collections import Counter
from pathlib import Path

BASE_PADRAO = Path(__file__).resolve().parent.parent / "data" / "base_conhecimento.json"
LIMIAR_CONFIANCA = 0.12

PALAVRAS_VAZIAS = {
    "a", "ao", "aos", "as", "com", "como", "da", "das", "de", "do", "dos",
    "e", "em", "eu", "me", "na", "nas", "no", "nos", "o", "os", "para",
    "por", "qual", "quais", "quando", "que", "se", "um", "uma", "usar",
}


def normalizar(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto)
    sem_acento = "".join(c for c in sem_acento if not unicodedata.combining(c))
    return sem_acento.lower()


def tokenizar(texto: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9_]+", normalizar(texto))
            if t not in PALAVRAS_VAZIAS and len(t) > 1]


class Assistente:
    def __init__(self, caminho_base: Path = BASE_PADRAO,
                 limiar: float = LIMIAR_CONFIANCA) -> None:
        self.limiar = limiar
        self.base = json.loads(Path(caminho_base).read_text(encoding="utf-8"))
        self.documentos = [self._texto(item) for item in self.base]
        self.idf = self._calcular_idf(self.documentos)
        self.vetores = [self._vetorizar(doc) for doc in self.documentos]

    @staticmethod
    def _texto(item: dict) -> str:
        partes = [item["titulo"], " ".join(item.get("palavras_chave", [])),
                  item["resposta"]]
        return " ".join(partes)

    @staticmethod
    def _calcular_idf(documentos: list[str]) -> dict[str, float]:
        total = len(documentos)
        frequencia = Counter()
        for doc in documentos:
            frequencia.update(set(tokenizar(doc)))
        return {termo: math.log((1 + total) / (1 + freq)) + 1.0
                for termo, freq in frequencia.items()}

    def _vetorizar(self, texto: str) -> dict[str, float]:
        contagem = Counter(tokenizar(texto))
        if not contagem:
            return {}
        vetor = {termo: (1 + math.log(qtd)) * self.idf.get(termo, 0.0)
                 for termo, qtd in contagem.items()}
        norma = math.sqrt(sum(v * v for v in vetor.values())) or 1.0
        return {termo: valor / norma for termo, valor in vetor.items()}

    @staticmethod
    def _cosseno(a: dict[str, float], b: dict[str, float]) -> float:
        menor, maior = (a, b) if len(a) < len(b) else (b, a)
        return sum(valor * maior.get(termo, 0.0) for termo, valor in menor.items())

    def responder(self, pergunta: str) -> dict:
        vetor_pergunta = self._vetorizar(pergunta)
        pontuacoes = [self._cosseno(vetor_pergunta, vetor)
                      for vetor in self.vetores]
        melhor = max(range(len(pontuacoes)), key=lambda i: pontuacoes[i])
        confianca = pontuacoes[melhor]
        if confianca < self.limiar:
            return {
                "respondeu": False,
                "confianca": round(confianca, 4),
                "resposta": (
                    "Não tenho informação suficiente na minha base para "
                    "responder isso com segurança. Posso ajudar com pandas, "
                    "SQL, visualização, preparação de dados e métricas de "
                    "machine learning. Reformule a dúvida com um desses temas?"
                ),
                "proximo_passo": "Reformular a pergunta dentro do escopo.",
                "fonte": None,
            }
        item = self.base[melhor]
        return {
            "respondeu": True,
            "id": item["id"],
            "titulo": item["titulo"],
            "confianca": round(confianca, 4),
            "resposta": item["resposta"],
            "proximo_passo": item["proximo_passo"],
            "fonte": item["fonte"],
        }


def formatar(resultado: dict) -> str:
    linhas = [f"Lia: {resultado['resposta']}",
              f"Próximo passo: {resultado['proximo_passo']}"]
    if resultado.get("fonte"):
        linhas.append(f"Fonte na base: {resultado['fonte']} "
                      f"(confiança {resultado['confianca']:.2f})")
    return "\n".join(linhas)


def main() -> None:
    parser = argparse.ArgumentParser(description="Assistente Lia")
    parser.add_argument("--pergunta", help="Pergunta única para o assistente")
    parser.add_argument("--demo", action="store_true",
                        help="Mostra perguntas de exemplo e as respostas")
    args = parser.parse_args()
    assistente = Assistente()
    if args.demo:
        exemplos = [
            "Como trato valores ausentes no pandas?",
            "Qual a diferença entre recall e precisão?",
            "Como faço um JOIN em SQL?",
            "Qual é a capital da França?",
        ]
        for pergunta in exemplos:
            print(f"\nVocê: {pergunta}")
            print(formatar(assistente.responder(pergunta)))
        return
    if args.pergunta:
        print(formatar(assistente.responder(args.pergunta)))
        return
    print("Olá! Sou a Lia, assistente de análise de dados. "
          "Digite 'sair' para encerrar.")
    while True:
        pergunta = input("\nVocê: ").strip()
        if normalizar(pergunta) in {"sair", "exit", "quit"}:
            print("Lia: Até logo! Bons estudos.")
            break
        if pergunta:
            print(formatar(assistente.responder(pergunta)))


if __name__ == "__main__":
    main()
