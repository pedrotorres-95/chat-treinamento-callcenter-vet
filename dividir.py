# Divide os Markdown em trechos com metadados (arquivo, título, contraexemplo)
import re
from pathlib import Path

PASTA_MARKDOWN = Path("data/markdown")
PADRAO_TITULO = re.compile(r"^(#{1,6})\s+(.+)$")


def montar_trecho(arquivo: str, titulo: str, linhas_corpo: list[str]) -> dict | None:
    """
    Empacota as linhas de uma seção e seus metadados e devolve o dicionário do trecho ou None, se não houver texto no corpo.
    """
    corpo = "\n".join(linhas_corpo).strip()
    if not corpo:
        return None

    contraexemplo = "CONTRAEXEMPLO" in titulo
    texto = f"{titulo}\n\n{corpo}"

    return {
        "arquivo": arquivo,
        "titulo": titulo,
        "contraexemplo": contraexemplo,
        "texto": texto,
    }


def dividir_arquivo(caminho: Path) -> list[dict]:
    """
    Lê um arquivo Markdown e separa suas seções pelos títulos, devolvendo a lista de trechos daquele arquivo.
    """
    trechos = []
    titulo_atual = ""
    linhas_corpo = []

    conteudo = caminho.read_text(encoding="utf-8")

    for linha in conteudo.splitlines():
        resultado = PADRAO_TITULO.match(linha)
        if resultado:
            trecho = montar_trecho(caminho.name, titulo_atual, linhas_corpo)
            if trecho:
                trechos.append(trecho)

            linhas_corpo = []

            titulo_atual = resultado.group(2).strip()
        else:
            linhas_corpo.append(linha)

    trecho = montar_trecho(caminho.name, titulo_atual, linhas_corpo)

    if trecho:
        trechos.append(trecho)

    return trechos


def carregar_trechos(pasta: Path = PASTA_MARKDOWN) -> list[dict]:
    """
    Percorre todos os arquivos parte*.md da pasta, em ordem, e junta todos os trechos numa lista única.
    """
    todos_os_trechos = []
    for caminho_arquivo in sorted(pasta.glob("parte*.md")):
        trechos_do_arquivo = dividir_arquivo(caminho_arquivo)
        todos_os_trechos.extend(trechos_do_arquivo)
    return todos_os_trechos


if __name__ == "__main__":
    amostra = carregar_trechos()
    print(f"Total de fichas no manual inteiro: {len(amostra)}")
    tamanhos = []
    for ficha in amostra:
        if ficha["contraexemplo"]:
            print(ficha["arquivo"], ficha["titulo"])

        tamanhos.append(len(ficha["texto"]))

    print(
        f"A menor ficha do Manual tem: {min(tamanhos)} caracteres e a maior: {max(tamanhos)} caracteres"
    )
