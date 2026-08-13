"""Gera uma apostila HTML autocontida a partir dos arquivos Markdown de estudo.

Uso:
    python gerar_apostila.py

Junta os bancos de questoes e as questoes discursivas em um unico "apostila.html",
com indice lateral e gabaritos recolhidos (clique para revelar).
"""

from __future__ import annotations

import html
import os
import re

DIRETORIO = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(DIRETORIO, "apostila.html")

ARQUIVOS = [
    ("guia-conceitos.md", "Guia de conceitos"),
    ("banco-questoes-engenharia-mecanica.md", "Parte 1 - Blocos 1 a 11"),
    ("banco-questoes-parte-2.md", "Parte 2 - Blocos 12 a 16"),
    ("questoes-discursivas-resolvidas.md", "Discursivas resolvidas"),
]

RE_TABELA = re.compile(r"^\s*\|")
RE_SEPARADOR = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
RE_LISTA = re.compile(r"^-\s+(.*)$")
RE_ORDENADA = re.compile(r"^(\d+)\.\s+(.*)$")
RE_TITULO = re.compile(r"^(#{1,6})\s+(.*)$")
RE_HR = re.compile(r"^-{3,}\s*$")


def slug(texto: str) -> str:
    texto = re.sub(r"[*`\[\]()]", "", texto).strip().lower()
    texto = re.sub(r"[^\w\s-]", "", texto, flags=re.UNICODE)
    return re.sub(r"\s+", "-", texto).strip("-")


def inline(texto: str) -> str:
    texto = html.escape(texto)
    texto = re.sub(r"\[([^\]]+)\]\(([^)]+\.md)\)", r"\1", texto)          # link entre arquivos
    texto = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', texto)
    texto = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", texto)
    texto = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", texto)
    texto = re.sub(r"`(.+?)`", r"<code>\1</code>", texto)
    return texto


def converter(md: str, prefixo: str) -> tuple[str, list[tuple[str, str]]]:
    """Converte Markdown em HTML. Devolve (html, indice de secoes h2)."""
    linhas = md.splitlines()
    saida: list[str] = []
    indice: list[tuple[str, str]] = []
    i = 0
    paragrafo: list[str] = []
    gabarito_aberto = False

    def fechar_paragrafo() -> None:
        if paragrafo:
            saida.append(f"<p>{inline(' '.join(paragrafo))}</p>")
            paragrafo.clear()

    def fechar_gabarito() -> None:
        nonlocal gabarito_aberto
        if gabarito_aberto:
            saida.append("</details>")
            gabarito_aberto = False

    while i < len(linhas):
        linha = linhas[i]

        if not linha.strip():
            fechar_paragrafo()
            i += 1
            continue

        # ---- tabela -------------------------------------------------------
        if RE_TABELA.match(linha):
            fechar_paragrafo()
            bloco = []
            while i < len(linhas) and RE_TABELA.match(linhas[i]):
                bloco.append(linhas[i])
                i += 1
            celulas = [
                [c.strip() for c in l.strip().strip("|").split("|")]
                for l in bloco
                if not RE_SEPARADOR.match(l)
            ]
            if celulas:
                cabecalho = "".join(f"<th>{inline(c)}</th>" for c in celulas[0])
                corpo = "".join(
                    "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in linha_) + "</tr>"
                    for linha_ in celulas[1:]
                )
                saida.append(
                    f"<div class='tabela'><table><thead><tr>{cabecalho}</tr></thead>"
                    f"<tbody>{corpo}</tbody></table></div>"
                )
            continue

        # ---- citacao ------------------------------------------------------
        if linha.startswith(">"):
            fechar_paragrafo()
            bloco = []
            while i < len(linhas) and linhas[i].startswith(">"):
                bloco.append(linhas[i].lstrip("> ").rstrip())
                i += 1
            texto = " ".join(l for l in bloco if l)
            saida.append(f"<blockquote>{inline(texto)}</blockquote>")
            continue

        # ---- regua --------------------------------------------------------
        if RE_HR.match(linha):
            fechar_paragrafo()
            fechar_gabarito()
            saida.append("<hr>")
            i += 1
            continue

        # ---- titulos ------------------------------------------------------
        titulo = RE_TITULO.match(linha)
        if titulo:
            fechar_paragrafo()
            nivel = len(titulo.group(1))
            texto = titulo.group(2)

            if texto.startswith("Gabarito comentado"):
                fechar_gabarito()
                saida.append(
                    f"<details class='gab'><summary>{inline(texto)}</summary>"
                )
                gabarito_aberto = True
                i += 1
                continue

            fechar_gabarito()
            ident = f"{prefixo}-{slug(texto)}"
            if nivel == 2:
                indice.append((ident, re.sub(r"^\d+\.\s*", "", texto)))
            saida.append(f"<h{nivel} id='{ident}'>{inline(texto)}</h{nivel}>")
            i += 1
            continue

        # ---- listas -------------------------------------------------------
        item = RE_LISTA.match(linha)
        ordenada = RE_ORDENADA.match(linha)
        if item or ordenada:
            fechar_paragrafo()
            tag = "ul" if item else "ol"
            itens: list[str] = []
            while i < len(linhas):
                atual = linhas[i]
                novo = RE_LISTA.match(atual) if tag == "ul" else RE_ORDENADA.match(atual)
                if novo:
                    itens.append(novo.group(1) if tag == "ul" else novo.group(2))
                elif atual.startswith("  ") and atual.strip() and itens:
                    itens[-1] += " " + atual.strip()
                else:
                    break
                i += 1
            classe = " class='alts'" if tag == "ul" and any(
                t.startswith("(") for t in itens
            ) else ""
            corpo = "".join(f"<li>{inline(t)}</li>" for t in itens)
            saida.append(f"<{tag}{classe}>{corpo}</{tag}>")
            continue

        paragrafo.append(linha.strip())
        i += 1

    fechar_paragrafo()
    fechar_gabarito()
    return "\n".join(saida), indice


TEMPLATE = r"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Apostila - Engenharia Mecanica | Petrobras / Transpetro</title>
<style>
  :root {
    --bg: #f5f6f8; --card: #fff; --texto: #1c1f23; --suave: #5c6570;
    --borda: #dfe3e8; --acento: #00915a; --acento-fraco: #e6f4ee;
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #14171a; --card: #1d2125; --texto: #e8eaed; --suave: #9aa4af;
      --borda: #2e343a; --acento: #3ddc97; --acento-fraco: #16302a;
    }
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; background: var(--bg); color: var(--texto); font-size: 16.5px;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    line-height: 1.65;
  }
  .layout { display: flex; gap: 28px; max-width: 1180px; margin: 0 auto; padding: 0 20px; }
  nav {
    position: sticky; top: 0; align-self: flex-start; height: 100vh; overflow-y: auto;
    width: 260px; flex: 0 0 260px; padding: 26px 0 40px; font-size: .86rem;
  }
  nav h3 {
    font-size: .72rem; text-transform: uppercase; letter-spacing: .08em;
    color: var(--suave); margin: 20px 0 7px;
  }
  nav a {
    display: block; padding: 5px 10px; border-radius: 7px; color: var(--texto);
    text-decoration: none; border-left: 2px solid transparent;
  }
  nav a:hover { background: var(--acento-fraco); border-left-color: var(--acento); }
  main { flex: 1; min-width: 0; padding: 26px 0 80px; }
  .doc {
    background: var(--card); border: 1px solid var(--borda); border-radius: 14px;
    padding: 30px 34px; margin-bottom: 26px;
  }
  h1 { font-size: 1.7rem; letter-spacing: -.02em; margin: 0 0 6px; }
  h2 {
    font-size: 1.25rem; margin: 38px 0 14px; padding-top: 14px;
    border-top: 1px solid var(--borda); scroll-margin-top: 12px;
  }
  h3 { font-size: 1.05rem; margin: 26px 0 10px; }
  p { margin: 10px 0; }
  ul, ol { margin: 10px 0; padding-left: 24px; }
  li { margin: 5px 0; }
  ul.alts { list-style: none; padding-left: 0; }
  ul.alts li {
    border: 1px solid var(--borda); border-radius: 9px; padding: 9px 13px; margin: 7px 0;
    background: var(--bg);
  }
  blockquote {
    margin: 16px 0; padding: 12px 16px; border-left: 3px solid var(--acento);
    background: var(--acento-fraco); border-radius: 0 9px 9px 0; color: var(--texto);
  }
  hr { border: 0; border-top: 1px solid var(--borda); margin: 30px 0; }
  code { background: var(--bg); border: 1px solid var(--borda); border-radius: 5px;
    padding: 1px 5px; font-size: .88em; }
  .tabela { overflow-x: auto; margin: 16px 0; }
  table { width: 100%; border-collapse: collapse; font-size: .92rem; }
  th, td { text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--borda); }
  th { font-size: .78rem; text-transform: uppercase; letter-spacing: .05em; color: var(--suave); }
  details.gab {
    margin: 18px 0; border: 1px solid var(--borda); border-radius: 11px;
    background: var(--bg); overflow: hidden;
  }
  details.gab > summary {
    cursor: pointer; padding: 12px 16px; font-weight: 600; font-size: .95rem;
    list-style: none; user-select: none; background: var(--acento-fraco);
  }
  details.gab > summary::before { content: "▸ "; color: var(--acento); }
  details.gab[open] > summary::before { content: "▾ "; }
  details.gab > *:not(summary) { padding: 0 16px; }
  details.gab > p:first-of-type { padding-top: 12px; }
  details.gab > *:last-child { padding-bottom: 14px; }
  .ferramentas {
    display: flex; gap: 10px; flex-wrap: wrap; align-items: center;
    margin-bottom: 22px; font-size: .88rem;
  }
  .ferramentas button {
    font: inherit; border: 1px solid var(--borda); background: var(--card);
    color: var(--texto); border-radius: 8px; padding: 7px 13px; cursor: pointer;
  }
  .ferramentas button:hover { border-color: var(--acento); }
  .ferramentas a { color: var(--acento); font-weight: 600; }
  @media (max-width: 900px) {
    nav { display: none; }
    .layout { padding: 0 12px; }
    .doc { padding: 20px 16px; }
  }
  @media print {
    nav, .ferramentas { display: none; }
    body { background: #fff; font-size: 11pt; }
    .doc { border: 0; padding: 0; }
    details.gab { border: 1px solid #ccc; }
    details.gab > *:not(summary) { display: block !important; }
  }
</style>
</head>
<body>
<div class="layout">
  <nav>__INDICE__</nav>
  <main>
    <div class="ferramentas">
      <button id="btn-abrir">Abrir todos os gabaritos</button>
      <button id="btn-fechar">Fechar todos</button>
      <a href="quiz.html">Ir para o quiz &rarr;</a>
    </div>
    __CORPO__
  </main>
</div>
<script>
  const gabs = () => document.querySelectorAll("details.gab");
  document.getElementById("btn-abrir").onclick = () => gabs().forEach(d => d.open = true);
  document.getElementById("btn-fechar").onclick = () => gabs().forEach(d => d.open = false);
</script>
</body>
</html>
"""


def main() -> None:
    corpo: list[str] = []
    navegacao: list[str] = []

    for indice_arquivo, (nome, rotulo) in enumerate(ARQUIVOS, start=1):
        caminho = os.path.join(DIRETORIO, nome)
        if not os.path.exists(caminho):
            print(f"  ! {nome} nao encontrado, ignorado")
            continue

        with open(caminho, encoding="utf-8") as arquivo:
            md = arquivo.read()

        prefixo = f"d{indice_arquivo}"
        html_doc, secoes = converter(md, prefixo)
        corpo.append(f"<section class='doc' id='{prefixo}'>{html_doc}</section>")

        links = "".join(
            f"<a href='#{ident}'>{html.escape(titulo)}</a>" for ident, titulo in secoes
        )
        navegacao.append(f"<h3>{html.escape(rotulo)}</h3>{links}")
        print(f"  {nome}: {len(secoes)} secoes")

    pagina = TEMPLATE.replace("__INDICE__", "".join(navegacao))
    pagina = pagina.replace("__CORPO__", "\n".join(corpo))

    with open(SAIDA, "w", encoding="utf-8") as arquivo:
        arquivo.write(pagina)

    print(f"\nApostila gerada: {os.path.basename(SAIDA)}")


if __name__ == "__main__":
    main()
