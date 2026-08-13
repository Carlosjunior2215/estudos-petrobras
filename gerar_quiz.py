"""Gera um quiz interativo (HTML autocontido) a partir dos bancos de questoes em Markdown.

Uso:
    python gerar_quiz.py

Le todos os arquivos "banco-questoes*.md" do diretorio, extrai as questoes de
multipla escolha com seus gabaritos comentados e escreve "quiz.html".

Para acrescentar questoes novas, basta seguir o mesmo formato do Markdown:

    ## <numero>. <Tema>

    **Q<n>.** enunciado

    - (A) alternativa
    - (B) alternativa

    ### Gabarito comentado - Bloco <numero>

    **Q<n> - (B).** comentario
"""

from __future__ import annotations

import glob
import html
import json
import os
import re

DIRETORIO = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(DIRETORIO, "quiz.html")

RE_TEMA = re.compile(r"^##\s+(\d+)\.\s+(.+?)\s*$")
RE_GABARITO = re.compile(r"^###\s+Gabarito comentado")
RE_QUESTAO = re.compile(r"^\*\*Q(\d+)\.\*\*\s*(.*)$")
RE_ALTERNATIVA = re.compile(r"^-\s+\(([A-E])\)\s*(.*)$")
RE_RESPOSTA = re.compile(r"^\*\*Q(\d+)\s+[—-]\s+\(([A-E])\)\.\*\*\s*(.*)$")
RE_FAIXA_TEXTO = re.compile(r"quest[õo]es\s+Q(\d+)\s+a\s+Q(\d+)", re.IGNORECASE)

LETRAS = "ABCDE"


def para_html(texto: str) -> str:
    """Escapa HTML e converte a formatacao inline do Markdown usada nos bancos."""
    texto = html.escape(texto.strip())
    texto = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", texto, flags=re.S)
    texto = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", texto, flags=re.S)
    texto = re.sub(r"`(.+?)`", r"<code>\1</code>", texto, flags=re.S)
    return texto


def analisar_arquivo(caminho: str) -> tuple[dict[int, dict], dict[int, str]]:
    """Extrai {numero: questao} e {numero: comentario} de um arquivo Markdown."""
    questoes: dict[int, dict] = {}
    respostas: dict[int, str] = {}

    tema = "Geral"
    modo = "questoes"
    atual: dict | None = None
    alternativa: str | None = None
    resposta_atual: int | None = None
    citacao: list[str] = []
    contextos: list[tuple[int, int, str]] = []

    with open(caminho, encoding="utf-8") as arquivo:
        linhas = arquivo.read().splitlines()

    for linha in linhas:
        if linha.startswith(">"):
            citacao.append(linha.lstrip("> ").rstrip())
            continue

        if citacao:
            bloco = "\n".join(l for l in citacao if l)
            faixa = RE_FAIXA_TEXTO.search(bloco)
            if faixa:
                corpo = " ".join(
                    l for l in citacao if l and not RE_FAIXA_TEXTO.search(l)
                ).strip().strip('"').strip("*").strip()
                contextos.append((int(faixa.group(1)), int(faixa.group(2)), corpo))
            citacao = []

        if RE_GABARITO.match(linha):
            modo = "respostas"
            atual = None
            continue

        cabecalho = RE_TEMA.match(linha)
        if cabecalho:
            tema = cabecalho.group(2)
            modo = "questoes"
            atual = None
            resposta_atual = None
            continue

        if linha.startswith("## "):  # secao sem numeracao (formulas, pegadinhas)
            modo = "ignorar"
            atual = None
            resposta_atual = None
            continue

        if modo == "questoes":
            inicio = RE_QUESTAO.match(linha)
            if inicio:
                numero = int(inicio.group(1))
                atual = {
                    "n": numero,
                    "tema": tema,
                    "enunciado": inicio.group(2).strip(),
                    "alternativas": {},
                }
                questoes[numero] = atual
                alternativa = None
                continue

            if atual is None:
                continue

            opcao = RE_ALTERNATIVA.match(linha)
            if opcao:
                alternativa = opcao.group(1)
                atual["alternativas"][alternativa] = opcao.group(2).strip()
                continue

            if linha.strip():
                if alternativa:
                    atual["alternativas"][alternativa] += " " + linha.strip()
                else:
                    atual["enunciado"] += " " + linha.strip()

        elif modo == "respostas":
            inicio = RE_RESPOSTA.match(linha)
            if inicio:
                resposta_atual = int(inicio.group(1))
                questao = questoes.get(resposta_atual)
                if questao is not None:
                    questao["correta"] = inicio.group(2)
                respostas[resposta_atual] = inicio.group(3).strip()
                continue

            if resposta_atual is not None and linha.strip():
                if linha.startswith("---"):
                    resposta_atual = None
                    continue
                respostas[resposta_atual] += " " + linha.strip()

    for inicio, fim, corpo in contextos:
        for numero in range(inicio, fim + 1):
            if numero in questoes:
                questoes[numero]["contexto"] = corpo

    return questoes, respostas


def montar_banco() -> list[dict]:
    arquivos = sorted(glob.glob(os.path.join(DIRETORIO, "banco-questoes*.md")))
    if not arquivos:
        raise SystemExit("Nenhum arquivo 'banco-questoes*.md' encontrado.")

    banco: list[dict] = []
    for caminho in arquivos:
        questoes, respostas = analisar_arquivo(caminho)
        for numero in sorted(questoes):
            questao = questoes[numero]
            if len(questao["alternativas"]) < 2:
                print(f"  ! Q{numero} ignorada: alternativas insuficientes")
                continue
            if "correta" not in questao:
                print(f"  ! Q{numero} ignorada: sem gabarito")
                continue
            banco.append(
                {
                    "n": numero,
                    "tema": questao["tema"],
                    "contexto": para_html(questao.get("contexto", "")),
                    "enunciado": para_html(questao["enunciado"]),
                    "alternativas": [
                        {"letra": letra, "texto": para_html(questao["alternativas"][letra])}
                        for letra in LETRAS
                        if letra in questao["alternativas"]
                    ],
                    "correta": questao["correta"],
                    "comentario": para_html(respostas.get(numero, "")),
                }
            )
        print(f"  {os.path.basename(caminho)}: {len(questoes)} questoes lidas")

    return banco


TEMPLATE = r"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Quiz - Engenheiro Mecanico | Petrobras / Transpetro</title>
<style>
  :root {
    --bg: #f5f6f8;
    --card: #ffffff;
    --texto: #1c1f23;
    --suave: #5c6570;
    --borda: #dfe3e8;
    --acento: #00915a;
    --acento-fraco: #e6f4ee;
    --erro: #c0392b;
    --erro-fraco: #fdecea;
    --destaque: #f0b323;
    --sombra: 0 1px 3px rgba(0,0,0,.08), 0 8px 24px rgba(0,0,0,.05);
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #14171a;
      --card: #1d2125;
      --texto: #e8eaed;
      --suave: #9aa4af;
      --borda: #2e343a;
      --acento: #3ddc97;
      --acento-fraco: #16302a;
      --erro: #ff7b6b;
      --erro-fraco: #331e1c;
      --sombra: 0 1px 3px rgba(0,0,0,.4), 0 8px 24px rgba(0,0,0,.3);
    }
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; padding: 24px 16px 64px;
    background: var(--bg); color: var(--texto);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    line-height: 1.6; font-size: 16px;
  }
  .wrap { max-width: 820px; margin: 0 auto; }
  header { text-align: center; margin-bottom: 28px; }
  header h1 { font-size: 1.5rem; margin: 0 0 4px; letter-spacing: -.02em; }
  header p { margin: 0; color: var(--suave); font-size: .92rem; }
  .card {
    background: var(--card); border: 1px solid var(--borda); border-radius: 14px;
    padding: 22px; box-shadow: var(--sombra); margin-bottom: 18px;
  }
  h2 { font-size: 1.05rem; margin: 0 0 14px; }
  .temas { display: grid; gap: 8px; margin-bottom: 18px; }
  .tema-item {
    display: flex; align-items: center; gap: 10px; padding: 9px 12px;
    border: 1px solid var(--borda); border-radius: 9px; cursor: pointer;
    transition: border-color .15s, background .15s; font-size: .93rem;
  }
  .tema-item:hover { border-color: var(--acento); }
  .tema-item input { accent-color: var(--acento); width: 16px; height: 16px; cursor: pointer; }
  .tema-item .qtd { margin-left: auto; color: var(--suave); font-size: .82rem; font-variant-numeric: tabular-nums; }
  .linha { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-bottom: 14px; }
  .linha label { font-size: .9rem; color: var(--suave); }
  select, button {
    font: inherit; border-radius: 9px; border: 1px solid var(--borda);
    padding: 9px 14px; background: var(--card); color: var(--texto); cursor: pointer;
  }
  button.primario {
    background: var(--acento); color: #04140e; border-color: var(--acento);
    font-weight: 600; padding: 11px 22px;
  }
  button.primario:hover { filter: brightness(1.08); }
  button.secundario:hover { border-color: var(--acento); }
  button:disabled { opacity: .45; cursor: not-allowed; }
  .mini { font-size: .85rem; padding: 7px 12px; }
  .barra { height: 6px; background: var(--borda); border-radius: 99px; overflow: hidden; margin-bottom: 6px; }
  .barra > div { height: 100%; background: var(--acento); width: 0; transition: width .3s ease; }
  .status { display: flex; justify-content: space-between; font-size: .84rem; color: var(--suave); margin-bottom: 16px; font-variant-numeric: tabular-nums; }
  .tag {
    display: inline-block; font-size: .74rem; text-transform: uppercase; letter-spacing: .06em;
    color: var(--suave); border: 1px solid var(--borda); border-radius: 99px;
    padding: 3px 10px; margin-bottom: 12px;
  }
  .contexto {
    background: var(--acento-fraco); border-left: 3px solid var(--acento);
    padding: 12px 14px; border-radius: 0 8px 8px 0; margin-bottom: 14px;
    font-size: .9rem; font-style: italic;
  }
  .enunciado { font-size: 1.02rem; margin-bottom: 18px; }
  .alts { display: grid; gap: 9px; }
  .alt {
    display: flex; gap: 11px; align-items: flex-start; text-align: left;
    padding: 12px 14px; border: 1px solid var(--borda); border-radius: 10px;
    background: var(--card); color: var(--texto); width: 100%; cursor: pointer;
    transition: border-color .15s, background .15s; line-height: 1.5;
  }
  .alt:hover:not(:disabled) { border-color: var(--acento); background: var(--acento-fraco); }
  .alt .letra {
    flex: 0 0 26px; height: 26px; border-radius: 7px; background: var(--bg);
    border: 1px solid var(--borda); display: grid; place-items: center;
    font-size: .82rem; font-weight: 600;
  }
  .alt.certa { border-color: var(--acento); background: var(--acento-fraco); }
  .alt.certa .letra { background: var(--acento); color: #04140e; border-color: var(--acento); }
  .alt.errada { border-color: var(--erro); background: var(--erro-fraco); }
  .alt.errada .letra { background: var(--erro); color: #fff; border-color: var(--erro); }
  .comentario {
    margin-top: 16px; padding: 14px 16px; border-radius: 10px;
    background: var(--bg); border: 1px solid var(--borda); font-size: .93rem;
  }
  .comentario .titulo { font-weight: 600; margin-bottom: 5px; font-size: .8rem;
    text-transform: uppercase; letter-spacing: .06em; color: var(--suave); }
  .rodape { display: flex; justify-content: space-between; gap: 10px; margin-top: 18px; }
  .placar { font-size: 2.6rem; font-weight: 700; text-align: center; margin: 6px 0 2px; letter-spacing: -.03em; }
  .placar-sub { text-align: center; color: var(--suave); margin-bottom: 22px; font-size: .92rem; }
  table { width: 100%; border-collapse: collapse; font-size: .9rem; }
  th, td { text-align: left; padding: 9px 6px; border-bottom: 1px solid var(--borda); }
  th { font-size: .78rem; text-transform: uppercase; letter-spacing: .05em; color: var(--suave); font-weight: 600; }
  td.num { text-align: right; font-variant-numeric: tabular-nums; }
  .medidor { height: 5px; background: var(--borda); border-radius: 99px; overflow: hidden; min-width: 70px; }
  .medidor > div { height: 100%; border-radius: 99px; }
  .oculto { display: none; }
  code { background: var(--bg); padding: 1px 5px; border-radius: 4px; font-size: .88em; }
  @media (max-width: 560px) {
    body { padding: 16px 12px 48px; }
    .card { padding: 16px; }
    .rodape { flex-direction: column-reverse; }
    .rodape button { width: 100%; }
  }
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>Quiz &mdash; Engenharia Mec&acirc;nica</h1>
    <p>Petrobras / Transpetro &middot; conhecimentos espec&iacute;ficos</p>
  </header>

  <section id="tela-inicio" class="card">
    <h2>Escolha os temas</h2>
    <div class="temas" id="lista-temas"></div>
    <div class="linha">
      <button class="secundario mini" id="btn-todos">Marcar todos</button>
      <button class="secundario mini" id="btn-nenhum">Desmarcar todos</button>
    </div>
    <div class="linha">
      <label for="qtd">Quantidade</label>
      <select id="qtd">
        <option value="10">10 quest&otilde;es</option>
        <option value="20" selected>20 quest&otilde;es</option>
        <option value="30">30 quest&otilde;es</option>
        <option value="50">50 quest&otilde;es</option>
        <option value="0">Todas as selecionadas</option>
      </select>
      <label for="ordem">Ordem</label>
      <select id="ordem">
        <option value="aleatoria" selected>Aleat&oacute;ria</option>
        <option value="sequencial">Sequencial</option>
      </select>
    </div>
    <div class="linha">
      <button class="primario" id="btn-iniciar">Iniciar</button>
      <button class="secundario" id="btn-erros">Refazer meus erros (<span id="qtd-erros">0</span>)</button>
    </div>
  </section>

  <section id="tela-quiz" class="oculto">
    <div class="barra"><div id="progresso"></div></div>
    <div class="status">
      <span id="status-pos"></span>
      <span id="status-acertos"></span>
    </div>
    <div class="card">
      <span class="tag" id="tag-tema"></span>
      <div class="contexto oculto" id="contexto"></div>
      <div class="enunciado" id="enunciado"></div>
      <div class="alts" id="alternativas"></div>
      <div class="comentario oculto" id="comentario">
        <div class="titulo">Gabarito comentado</div>
        <div id="comentario-texto"></div>
      </div>
      <div class="rodape">
        <button class="secundario" id="btn-sair">Encerrar</button>
        <button class="primario oculto" id="btn-proxima">Pr&oacute;xima</button>
      </div>
    </div>
  </section>

  <section id="tela-fim" class="card oculto">
    <div class="placar" id="placar"></div>
    <div class="placar-sub" id="placar-sub"></div>
    <table id="tabela-temas"></table>
    <div class="linha" style="margin-top:22px">
      <button class="primario" id="btn-reiniciar">Novo simulado</button>
      <button class="secundario" id="btn-revisar">Refazer os erros desta rodada</button>
    </div>
  </section>
</div>

<script>
const BANCO = __QUESTOES_JSON__;

const $ = (id) => document.getElementById(id);
const CHAVE_ERROS = "quiz-petrobras-erros";

let fila = [], indice = 0, acertos = 0, respondida = false;
let porTema = {}, errosRodada = [];

function lerErros() {
  try { return JSON.parse(localStorage.getItem(CHAVE_ERROS)) || []; } catch (e) { return []; }
}
function gravarErros(lista) {
  try { localStorage.setItem(CHAVE_ERROS, JSON.stringify([...new Set(lista)])); } catch (e) {}
}
function atualizarContadorErros() { $("qtd-erros").textContent = lerErros().length; }

const temas = [...new Set(BANCO.map(q => q.tema))];

function montarTemas() {
  $("lista-temas").innerHTML = temas.map((tema, i) => {
    const total = BANCO.filter(q => q.tema === tema).length;
    return `<label class="tema-item">
      <input type="checkbox" value="${tema.replace(/"/g, "&quot;")}" checked>
      <span>${tema}</span><span class="qtd">${total}</span>
    </label>`;
  }).join("");
}

function temasSelecionados() {
  return [...document.querySelectorAll('#lista-temas input:checked')].map(e => e.value);
}

function embaralhar(lista) {
  const copia = [...lista];
  for (let i = copia.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copia[i], copia[j]] = [copia[j], copia[i]];
  }
  return copia;
}

function iniciar(questoes) {
  if (!questoes.length) { alert("Selecione ao menos um tema com questoes."); return; }
  fila = questoes; indice = 0; acertos = 0; porTema = {}; errosRodada = [];
  $("tela-inicio").classList.add("oculto");
  $("tela-fim").classList.add("oculto");
  $("tela-quiz").classList.remove("oculto");
  mostrar();
}

function mostrar() {
  respondida = false;
  const q = fila[indice];
  $("tag-tema").textContent = `${q.tema} · Q${q.n}`;
  $("enunciado").innerHTML = q.enunciado;
  const ctx = $("contexto");
  if (q.contexto) { ctx.innerHTML = q.contexto; ctx.classList.remove("oculto"); }
  else { ctx.classList.add("oculto"); }

  $("alternativas").innerHTML = q.alternativas.map(a =>
    `<button class="alt" data-letra="${a.letra}">
       <span class="letra">${a.letra}</span><span>${a.texto}</span>
     </button>`).join("");
  document.querySelectorAll(".alt").forEach(b =>
    b.addEventListener("click", () => responder(b.dataset.letra)));

  $("comentario").classList.add("oculto");
  $("btn-proxima").classList.add("oculto");
  $("btn-proxima").textContent = indice === fila.length - 1 ? "Ver resultado" : "Proxima";
  atualizarStatus();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function atualizarStatus() {
  $("status-pos").textContent = `Questao ${indice + 1} de ${fila.length}`;
  const pct = fila.length ? Math.round((acertos / Math.max(indice + (respondida ? 1 : 0), 1)) * 100) : 0;
  $("status-acertos").textContent = `${acertos} acerto(s)${indice > 0 || respondida ? ` · ${pct}%` : ""}`;
  $("progresso").style.width = `${((indice + (respondida ? 1 : 0)) / fila.length) * 100}%`;
}

function responder(letra) {
  if (respondida) return;
  respondida = true;
  const q = fila[indice];
  const certo = letra === q.correta;

  porTema[q.tema] = porTema[q.tema] || { certas: 0, total: 0 };
  porTema[q.tema].total++;

  if (certo) {
    acertos++;
    porTema[q.tema].certas++;
    gravarErros(lerErros().filter(n => n !== q.n));
  } else {
    errosRodada.push(q.n);
    gravarErros([...lerErros(), q.n]);
  }

  document.querySelectorAll(".alt").forEach(b => {
    b.disabled = true;
    if (b.dataset.letra === q.correta) b.classList.add("certa");
    else if (b.dataset.letra === letra) b.classList.add("errada");
  });

  $("comentario-texto").innerHTML =
    `<strong>Resposta: ${q.correta}</strong> &mdash; ${q.comentario}`;
  $("comentario").classList.remove("oculto");
  $("btn-proxima").classList.remove("oculto");
  atualizarStatus();
  atualizarContadorErros();
}

function proxima() {
  if (indice < fila.length - 1) { indice++; mostrar(); }
  else { finalizar(); }
}

function finalizar() {
  $("tela-quiz").classList.add("oculto");
  $("tela-fim").classList.remove("oculto");
  const pct = Math.round((acertos / fila.length) * 100);
  $("placar").textContent = `${pct}%`;
  $("placar-sub").textContent = `${acertos} de ${fila.length} questoes corretas`;

  const linhas = Object.entries(porTema)
    .sort((a, b) => (a[1].certas / a[1].total) - (b[1].certas / b[1].total))
    .map(([tema, d]) => {
      const p = Math.round((d.certas / d.total) * 100);
      const cor = p >= 70 ? "var(--acento)" : p >= 50 ? "var(--destaque)" : "var(--erro)";
      return `<tr>
        <td>${tema}</td>
        <td style="width:90px"><div class="medidor"><div style="width:${p}%;background:${cor}"></div></div></td>
        <td class="num" style="width:70px">${d.certas}/${d.total}</td>
      </tr>`;
    }).join("");

  $("tabela-temas").innerHTML =
    `<thead><tr><th>Tema</th><th>Desempenho</th><th class="num">Acertos</th></tr></thead><tbody>${linhas}</tbody>`;
  $("btn-revisar").disabled = errosRodada.length === 0;
  $("btn-revisar").textContent = `Refazer os ${errosRodada.length} erro(s) desta rodada`;
  window.scrollTo({ top: 0, behavior: "smooth" });
}

$("btn-iniciar").addEventListener("click", () => {
  const sel = temasSelecionados();
  let questoes = BANCO.filter(q => sel.includes(q.tema));
  if ($("ordem").value === "aleatoria") questoes = embaralhar(questoes);
  else questoes.sort((a, b) => a.n - b.n);
  const limite = parseInt($("qtd").value, 10);
  if (limite > 0) questoes = questoes.slice(0, limite);
  iniciar(questoes);
});

$("btn-erros").addEventListener("click", () => {
  const erros = lerErros();
  if (!erros.length) { alert("Nenhum erro registrado ainda. Faca um simulado primeiro."); return; }
  iniciar(embaralhar(BANCO.filter(q => erros.includes(q.n))));
});

$("btn-revisar").addEventListener("click", () =>
  iniciar(embaralhar(BANCO.filter(q => errosRodada.includes(q.n)))));

$("btn-proxima").addEventListener("click", proxima);
$("btn-sair").addEventListener("click", finalizar);
$("btn-reiniciar").addEventListener("click", () => {
  $("tela-fim").classList.add("oculto");
  $("tela-inicio").classList.remove("oculto");
  atualizarContadorErros();
});
$("btn-todos").addEventListener("click", () =>
  document.querySelectorAll('#lista-temas input').forEach(e => e.checked = true));
$("btn-nenhum").addEventListener("click", () =>
  document.querySelectorAll('#lista-temas input').forEach(e => e.checked = false));

document.addEventListener("keydown", (ev) => {
  if ($("tela-quiz").classList.contains("oculto")) return;
  const tecla = ev.key.toUpperCase();
  if ("ABCDE".includes(tecla) && !respondida) responder(tecla);
  if ((ev.key === "Enter" || ev.key === " ") && respondida) { ev.preventDefault(); proxima(); }
});

montarTemas();
atualizarContadorErros();
</script>
</body>
</html>
"""


def main() -> None:
    print("Lendo bancos de questoes...")
    banco = montar_banco()
    banco.sort(key=lambda q: q["n"])

    html_final = TEMPLATE.replace(
        "__QUESTOES_JSON__", json.dumps(banco, ensure_ascii=False)
    )
    with open(SAIDA, "w", encoding="utf-8") as arquivo:
        arquivo.write(html_final)

    temas: dict[str, int] = {}
    for questao in banco:
        temas[questao["tema"]] = temas.get(questao["tema"], 0) + 1

    print(f"\n{len(banco)} questoes exportadas para {os.path.basename(SAIDA)}\n")
    for tema, total in temas.items():
        print(f"  {total:>3}  {tema}")


if __name__ == "__main__":
    main()
