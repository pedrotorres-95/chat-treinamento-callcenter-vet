# Divide os Markdown em trechos com metadados (arquivo, título, contraexemplo)
import re
from pathlib import Path

PASTA_MARKDOWN = Path(__file__).parent / "data" / "markdown"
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
    titulos_por_nivel = {}
    linhas_corpo = []

    conteudo = caminho.read_text(encoding="utf-8")

    for linha in conteudo.splitlines():
        resultado = PADRAO_TITULO.match(linha)
        if resultado:
            trecho = montar_trecho(caminho.name, titulo_atual, linhas_corpo)
            if trecho:
                trechos.append(trecho)

            linhas_corpo = []

            nivel = len(resultado.group(1))
            titulos_por_nivel[nivel] = resultado.group(2).strip()

            for n in range(nivel + 1, 7):
                titulos_por_nivel.pop(n, None)

            caminho_titulos = []
            for n in range(2, 7):
                if n in titulos_por_nivel:
                    caminho_titulos.append(titulos_por_nivel[n])

            if caminho_titulos:
                titulo_atual = " > ".join(caminho_titulos)
            else:
                titulo_atual = titulos_por_nivel.get(1, "")

        else:
            linhas_corpo.append(linha)

    trecho = montar_trecho(caminho.name, titulo_atual, linhas_corpo)

    if trecho:
        trechos.append(trecho)

    for numero, item in enumerate(trechos, start=1):
        item["id"] = f"{caminho.stem}#{numero:03d}"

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
    print(f"Total de trechos no manual inteiro: {len(amostra)}")
    tamanhos = []
    for trecho in amostra:
        if trecho["contraexemplo"]:
            print(trecho["id"], trecho["titulo"])

        tamanhos.append(len(trecho["texto"]))

    print(
        f"O menor trecho do Manual tem: {min(tamanhos)} caracteres e o maior: {max(tamanhos)} caracteres"
    )
