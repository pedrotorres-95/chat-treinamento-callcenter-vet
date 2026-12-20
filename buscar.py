# Retorna os k trechos mais similares à pergunta

import json

import numpy as np
from sentence_transformers import SentenceTransformer

from indexar import ARQUIVO_EMBEDDINGS, ARQUIVO_TRECHOS, MODELO_EMBEDDING


def carregar_recursos():
    """
    Carrega os recursos (modelo de embedding, os trechos em json e os trechos embedados) para serem utilizados na fase de busca.
    """
    embeddings = np.load(ARQUIVO_EMBEDDINGS)
    texto_bruto = ARQUIVO_TRECHOS.read_text(encoding="utf-8")
    trechos = json.loads(texto_bruto)

    modelo = SentenceTransformer(MODELO_EMBEDDING)

    return embeddings, trechos, modelo


def buscar(
    pergunta: str,
    embeddings: np.ndarray,
    trechos: list[dict],
    modelo: SentenceTransformer,
    k: int = 5,
    incluir_contraexemplos: bool = True,
) -> list[dict]:
    """
    Encontra os k trechos mais similares por similaridade de cosseno, filtrando contraexemplos e devolve uma lista de trechos acompanhados da nota de similaridade.
    """
    embeddings_consulta = modelo.encode(f"query: {pergunta}", normalize_embeddings=True)
    pontuacoes = embeddings @ embeddings_consulta
    posicoes_ordenadas = np.argsort(pontuacoes)[::-1]

    encontrados = []
    for pos in posicoes_ordenadas:
        trecho = trechos[pos]
        if not incluir_contraexemplos and trecho["contraexemplo"]:
            continue

        copia_trecho = trecho.copy()

        copia_trecho["similaridade"] = float(pontuacoes[pos])
        encontrados.append(copia_trecho)

        if len(encontrados) == k:
            break

    return encontrados


if __name__ == "__main__":
    embeddings, trechos, modelo = carregar_recursos()
    perguntas_teste = [
        "O que devo registrar no CRM ao pegar um caso?",
        "Posso dividir o pagamento entre pix e cartão?",
        "O tutor perguntou se o cão de 11 anos aguenta a anestesia, posso dizer que normalmente dá tudo certo?",
        "A clínica tem estacionamento próprio?",
    ]

    for pergunta in perguntas_teste:
        print(f"\n=== Pergunta: {pergunta} ===")

        resultados = buscar(pergunta, embeddings, trechos, modelo, k=3)

        for resultado in resultados:
            tag = "[CONTRAEXEMPLO] " if resultado["contraexemplo"] else ""
            print(
                f"{resultado['similaridade']:.3f} | {resultado['id']} | {tag}{resultado['titulo']}"
            )
