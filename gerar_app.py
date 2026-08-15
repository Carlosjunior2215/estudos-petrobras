"""Gera o aplicativo de estudos completo (app.html) em um unico arquivo.

Uso:
    python gerar_app.py

Junta em uma so pagina:
  - Guia de conceitos, bancos de questoes e discursivas (leitura)
  - Quiz interativo com as 140 questoes
  - Painel de progresso salvo no proprio navegador
  - Busca global por assunto

Reaproveita o parser de questoes de gerar_quiz.py e o conversor de Markdown de
gerar_apostila.py, para nao duplicar logica.
"""

from __future__ import annotations

import hashlib
import html
import json
import math
import os
import struct
import zlib

from gerar_apostila import converter
from gerar_quiz import montar_banco

DIRETORIO = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(DIRETORIO, "app.html")

DOCUMENTOS = [
    ("guia-conceitos.md", "Guia de conceitos", "Entenda o porque de cada assunto"),
    ("banco-questoes-engenharia-mecanica.md", "Questoes - Parte 1", "Blocos 1 a 11"),
    ("banco-questoes-parte-2.md", "Questoes - Parte 2", "Blocos 12 a 16"),
    ("banco-questoes-provas-anteriores.md", "Provas anteriores", "Questoes oficiais da banca"),
    ("questoes-discursivas-resolvidas.md", "Discursivas", "12 problemas resolvidos"),
]

TEMPLATE = r"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Estudos Petrobras / Transpetro - Engenharia Mecanica</title>
<meta name="theme-color" content="#00915a">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Estudos">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" href="icone-192.png">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>&#9881;</text></svg>">
<style>
  :root {
    --bg: #f4f6f8; --card: #fff; --texto: #1c1f23; --suave: #5c6570;
    --borda: #dfe3e8; --acento: #00915a; --acento-fraco: #e6f4ee;
    --erro: #c0392b; --erro-fraco: #fdecea; --destaque: #e0a11b;
    --topo: #ffffff;
  }
  html[data-tema="escuro"] {
    --bg: #14171a; --card: #1d2125; --texto: #e8eaed; --suave: #9aa4af;
    --borda: #2e343a; --acento: #3ddc97; --acento-fraco: #16302a;
    --erro: #ff7b6b; --erro-fraco: #331e1c; --destaque: #f0b323;
    --topo: #1a1e21;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; background: var(--bg); color: var(--texto); font-size: 16px;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    line-height: 1.62;
  }
  /* ---------- barra superior ---------- */
  .topo {
    position: sticky; top: 0; z-index: 30; background: var(--topo);
    border-bottom: 1px solid var(--borda); display: flex; align-items: center;
    gap: 14px; padding: 10px 18px;
  }
  .marca { font-weight: 700; letter-spacing: -.02em; white-space: nowrap; }
  .marca span { color: var(--acento); }
  .busca { flex: 1; max-width: 420px; position: relative; }
  .busca input {
    width: 100%; font: inherit; padding: 8px 12px 8px 34px; border-radius: 9px;
    border: 1px solid var(--borda); background: var(--bg); color: var(--texto);
  }
  .busca::before {
    content: "\1F50D"; position: absolute; left: 11px; top: 50%;
    transform: translateY(-50%); opacity: .5; font-size: .85rem;
  }
  .topo button {
    font: inherit; border: 1px solid var(--borda); background: var(--card);
    color: var(--texto); border-radius: 9px; padding: 7px 12px; cursor: pointer;
  }
  .topo button:hover { border-color: var(--acento); }
  /* ---------- layout ---------- */
  .layout { display: flex; align-items: flex-start; max-width: 1280px; margin: 0 auto; }
  aside {
    position: sticky; top: 57px; height: calc(100vh - 57px); overflow-y: auto;
    width: 250px; flex: 0 0 250px; padding: 18px 12px 40px;
  }
  .menu { display: grid; gap: 3px; margin-bottom: 20px; }
  .menu button {
    font: inherit; text-align: left; border: 0; background: transparent; cursor: pointer;
    color: var(--texto); padding: 9px 12px; border-radius: 9px; display: flex;
    align-items: center; gap: 9px; width: 100%;
  }
  .menu button:hover { background: var(--acento-fraco); }
  .menu button.ativo { background: var(--acento); color: #04140e; font-weight: 600; }
  .menu .ico { width: 18px; text-align: center; }
  .sub h4 {
    font-size: .7rem; text-transform: uppercase; letter-spacing: .09em;
    color: var(--suave); margin: 0 0 6px 12px;
  }
  .sub a {
    display: block; font-size: .84rem; color: var(--suave); text-decoration: none;
    padding: 4px 12px; border-left: 2px solid var(--borda); margin-left: 12px;
  }
  .sub a:hover { color: var(--acento); border-left-color: var(--acento); }
  main { flex: 1; min-width: 0; padding: 22px 20px 80px; }
  .view { display: none; }
  .view.ativa { display: block; }
  .card {
    background: var(--card); border: 1px solid var(--borda); border-radius: 14px;
    padding: 26px 30px; margin-bottom: 18px;
  }
  /* ---------- conteudo dos documentos ---------- */
  h1 { font-size: 1.6rem; letter-spacing: -.02em; margin: 0 0 6px; }
  h2 { font-size: 1.22rem; margin: 34px 0 12px; padding-top: 13px;
       border-top: 1px solid var(--borda); scroll-margin-top: 70px; }
  h3 { font-size: 1.03rem; margin: 24px 0 9px; scroll-margin-top: 70px; }
  p { margin: 10px 0; }
  ul, ol { margin: 10px 0; padding-left: 24px; }
  li { margin: 5px 0; }
  ul.alts { list-style: none; padding-left: 0; }
  ul.alts li { border: 1px solid var(--borda); border-radius: 9px; padding: 8px 13px;
    margin: 6px 0; background: var(--bg); }
  blockquote { margin: 15px 0; padding: 12px 16px; border-left: 3px solid var(--acento);
    background: var(--acento-fraco); border-radius: 0 9px 9px 0; }
  hr { border: 0; border-top: 1px solid var(--borda); margin: 28px 0; }
  code { background: var(--bg); border: 1px solid var(--borda); border-radius: 5px;
    padding: 1px 5px; font-size: .88em; }
  .tabela { overflow-x: auto; margin: 15px 0; }
  table { width: 100%; border-collapse: collapse; font-size: .92rem; }
  th, td { text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--borda); }
  th { font-size: .77rem; text-transform: uppercase; letter-spacing: .05em; color: var(--suave); }
  td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; }
  details.gab { margin: 16px 0; border: 1px solid var(--borda); border-radius: 11px;
    background: var(--bg); overflow: hidden; }
  details.gab > summary { cursor: pointer; padding: 11px 16px; font-weight: 600;
    font-size: .94rem; list-style: none; user-select: none; background: var(--acento-fraco); }
  details.gab > summary::before { content: "\25B8 "; color: var(--acento); }
  details.gab[open] > summary::before { content: "\25BE "; }
  details.gab > *:not(summary) { padding: 0 16px; }
  details.gab > p:first-of-type { padding-top: 11px; }
  details.gab > *:last-child { padding-bottom: 13px; }
  /* ---------- painel inicial ---------- */
  .saudacao { font-size: 1.45rem; font-weight: 700; letter-spacing: -.02em; margin-bottom: 2px; }
  .sub-saudacao { color: var(--suave); margin-bottom: 22px; }
  .indicadores { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px,1fr));
    gap: 12px; margin-bottom: 20px; }
  .indicador { background: var(--card); border: 1px solid var(--borda); border-radius: 12px;
    padding: 15px 17px; }
  .indicador .valor { font-size: 1.7rem; font-weight: 700; letter-spacing: -.03em;
    font-variant-numeric: tabular-nums; }
  .indicador .rotulo { font-size: .78rem; text-transform: uppercase; letter-spacing: .06em;
    color: var(--suave); }
  .acoes { display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 8px; }
  button.primario { font: inherit; background: var(--acento); color: #04140e; border: 0;
    border-radius: 10px; padding: 11px 20px; font-weight: 600; cursor: pointer; }
  button.primario:hover { filter: brightness(1.08); }
  button.secundario { font: inherit; background: var(--card); color: var(--texto);
    border: 1px solid var(--borda); border-radius: 10px; padding: 11px 18px; cursor: pointer; }
  button.secundario:hover { border-color: var(--acento); }
  button:disabled { opacity: .45; cursor: not-allowed; }
  .medidor { height: 6px; background: var(--borda); border-radius: 99px; overflow: hidden; min-width: 60px; }
  .medidor > div { height: 100%; border-radius: 99px; }
  /* ---------- quiz ---------- */
  .temas { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px,1fr)); gap: 7px; margin-bottom: 16px; }
  .tema-item { display: flex; align-items: center; gap: 10px; padding: 8px 12px;
    border: 1px solid var(--borda); border-radius: 9px; cursor: pointer; font-size: .9rem; }
  .tema-item:hover { border-color: var(--acento); }
  .tema-item input { accent-color: var(--acento); width: 16px; height: 16px; }
  .tema-item .qtd { margin-left: auto; color: var(--suave); font-size: .8rem; }
  .linha { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-bottom: 14px; }
  .linha label { font-size: .88rem; color: var(--suave); }
  select { font: inherit; border-radius: 9px; border: 1px solid var(--borda);
    padding: 9px 12px; background: var(--card); color: var(--texto); cursor: pointer; }
  .barra { height: 6px; background: var(--borda); border-radius: 99px; overflow: hidden; margin-bottom: 6px; }
  .barra > div { height: 100%; background: var(--acento); width: 0; transition: width .3s; }
  .status { display: flex; justify-content: space-between; font-size: .84rem;
    color: var(--suave); margin-bottom: 14px; font-variant-numeric: tabular-nums; }
  .tag { display: inline-block; font-size: .73rem; text-transform: uppercase; letter-spacing: .06em;
    color: var(--suave); border: 1px solid var(--borda); border-radius: 99px; padding: 3px 10px; margin-bottom: 12px; }
  .contexto { background: var(--acento-fraco); border-left: 3px solid var(--acento);
    padding: 12px 14px; border-radius: 0 8px 8px 0; margin-bottom: 14px; font-size: .9rem; font-style: italic; }
  .enunciado { font-size: 1.01rem; margin-bottom: 16px; }
  .opcoes { display: grid; gap: 8px; }
  .alt { display: flex; gap: 11px; align-items: flex-start; text-align: left; padding: 11px 14px;
    border: 1px solid var(--borda); border-radius: 10px; background: var(--card); color: var(--texto);
    width: 100%; cursor: pointer; font: inherit; line-height: 1.5; }
  .alt:hover:not(:disabled) { border-color: var(--acento); background: var(--acento-fraco); }
  .alt .letra { flex: 0 0 26px; height: 26px; border-radius: 7px; background: var(--bg);
    border: 1px solid var(--borda); display: grid; place-items: center; font-size: .82rem; font-weight: 600; }
  .alt.certa { border-color: var(--acento); background: var(--acento-fraco); }
  .alt.certa .letra { background: var(--acento); color: #04140e; border-color: var(--acento); }
  .alt.errada { border-color: var(--erro); background: var(--erro-fraco); }
  .alt.errada .letra { background: var(--erro); color: #fff; border-color: var(--erro); }
  .comentario { margin-top: 15px; padding: 14px 16px; border-radius: 10px;
    background: var(--bg); border: 1px solid var(--borda); font-size: .93rem; }
  .comentario .titulo { font-weight: 600; margin-bottom: 4px; font-size: .78rem;
    text-transform: uppercase; letter-spacing: .06em; color: var(--suave); }
  .rodape-quiz { display: flex; justify-content: space-between; gap: 10px; margin-top: 16px; }
  .placar { font-size: 2.6rem; font-weight: 700; text-align: center; margin: 4px 0 2px; letter-spacing: -.03em; }
  .placar-sub { text-align: center; color: var(--suave); margin-bottom: 20px; }
  /* ---------- busca ---------- */
  .resultados { position: fixed; inset: 57px 0 0; background: var(--bg); z-index: 25;
    overflow-y: auto; padding: 24px 20px 60px; display: none; }
  .resultados.aberta { display: block; }
  .resultados .interno { max-width: 800px; margin: 0 auto; }
  .resultado { background: var(--card); border: 1px solid var(--borda); border-radius: 11px;
    padding: 14px 17px; margin-bottom: 9px; cursor: pointer; }
  .resultado:hover { border-color: var(--acento); }
  .resultado .meta { font-size: .74rem; text-transform: uppercase; letter-spacing: .06em;
    color: var(--suave); margin-bottom: 3px; }
  .resultado .resposta { display: none; margin-top: 10px; padding-top: 10px;
    border-top: 1px solid var(--borda); font-size: .92rem; }
  .resultado.aberto .resposta { display: block; }
  mark { background: var(--destaque); color: #14171a; border-radius: 3px; padding: 0 2px; }
  .oculto { display: none !important; }
  /* ---------- navegacao no celular ---------- */
  .so-mobile { display: none; }
  .fundo { position: fixed; inset: 57px 0 0; background: rgba(0,0,0,.45); z-index: 27; display: none; }
  .fundo.ativo { display: block; }
  @media (max-width: 900px) {
    .so-mobile { display: block; }
    aside {
      position: fixed; top: 57px; left: 0; bottom: 0; height: auto; z-index: 28;
      width: min(300px, 84vw); flex-basis: auto; background: var(--card);
      border-right: 1px solid var(--borda); padding-top: 14px;
      transform: translateX(-102%); transition: transform .22s ease;
    }
    aside.aberta { transform: none; box-shadow: 0 0 40px rgba(0,0,0,.3); }
    .menu button { padding: 12px; }
    .sub a { padding: 8px 12px; }
    main { padding: 16px 12px 70px; }
    .card { padding: 18px 16px; }
    .indicadores { grid-template-columns: repeat(2, 1fr); }
    .rodape-quiz { flex-direction: column-reverse; }
    .rodape-quiz button { width: 100%; }
    .acoes button { flex: 1 1 100%; }
    .alt { padding: 13px 14px; }
    h2 { font-size: 1.12rem; }
    .resultados { padding: 18px 12px 60px; }
  }
  @media (max-width: 560px) {
    .marca { display: none; }
    .busca { max-width: none; }
  }
</style>
</head>
<body>

<div class="topo">
  <button class="so-mobile" id="btn-menu" title="Menu" aria-label="Menu">&#9776;</button>
  <div class="marca">&#9881; Estudos <span>Petrobras</span></div>
  <div class="busca">
    <input id="campo-busca" type="search" placeholder="Buscar assunto (ex.: NPSH, sensitizacao, surge)" autocomplete="off">
  </div>
  <button id="btn-tema" title="Alternar tema claro/escuro">&#9681;</button>
</div>

<div class="resultados" id="resultados"><div class="interno" id="resultados-interno"></div></div>
<div class="fundo" id="fundo"></div>

<div class="layout">
  <aside>
    <div class="menu" id="menu"></div>
    <div class="sub" id="sub-indice"></div>
  </aside>

  <main>
    <!-- ============ INICIO ============ -->
    <section class="view ativa" id="view-inicio">
      <div class="saudacao">Bom estudo.</div>
      <div class="sub-saudacao" id="frase-progresso"></div>

      <div class="indicadores">
        <div class="indicador"><div class="valor" id="ind-respondidas">0</div><div class="rotulo">Questoes vistas</div></div>
        <div class="indicador"><div class="valor" id="ind-acerto">-</div><div class="rotulo">Aproveitamento</div></div>
        <div class="indicador"><div class="valor" id="ind-erros">0</div><div class="rotulo">A revisar</div></div>
        <div class="indicador"><div class="valor" id="ind-total">0</div><div class="rotulo">Total no banco</div></div>
      </div>

      <div class="acoes">
        <button class="primario" id="btn-rapido">Simulado rapido (20 questoes)</button>
        <button class="secundario" id="btn-revisar-erros">Revisar meus erros</button>
        <button class="secundario" id="btn-montar">Montar simulado</button>
      </div>

      <div class="card" style="margin-top:18px">
        <h3 style="margin-top:0">Desempenho por tema</h3>
        <div id="tabela-progresso"><p style="color:var(--suave)">Responda algumas questoes para ver seu desempenho por tema.</p></div>
        <div class="linha" style="margin-top:16px">
          <button class="secundario" id="btn-zerar">Zerar meu progresso</button>
        </div>
      </div>
    </section>

    <!-- ============ DOCUMENTOS ============ -->
    __DOCUMENTOS__

    <!-- ============ QUIZ ============ -->
    <section class="view" id="view-quiz">
      <div id="quiz-setup">
        <div class="card">
          <h2 style="border:0;margin:0 0 14px;padding:0">Montar simulado</h2>
          <div class="temas" id="lista-temas"></div>
          <div class="linha">
            <button class="secundario" id="btn-todos" style="padding:7px 12px;font-size:.85rem">Marcar todos</button>
            <button class="secundario" id="btn-nenhum" style="padding:7px 12px;font-size:.85rem">Desmarcar todos</button>
          </div>
          <div class="linha">
            <label for="qtd">Quantidade</label>
            <select id="qtd">
              <option value="10">10 questoes</option>
              <option value="20" selected>20 questoes</option>
              <option value="30">30 questoes</option>
              <option value="50">50 questoes</option>
              <option value="0">Todas as selecionadas</option>
            </select>
            <label for="ordem">Ordem</label>
            <select id="ordem">
              <option value="aleatoria" selected>Aleatoria</option>
              <option value="sequencial">Sequencial</option>
            </select>
            <label for="filtro">Filtro</label>
            <select id="filtro">
              <option value="todas" selected>Todas</option>
              <option value="ineditas">Somente ineditas</option>
              <option value="erradas">Somente as que errei</option>
            </select>
          </div>
          <button class="primario" id="btn-iniciar">Iniciar simulado</button>
        </div>
      </div>

      <div id="quiz-jogo" class="oculto">
        <div class="barra"><div id="progresso"></div></div>
        <div class="status"><span id="status-pos"></span><span id="status-acertos"></span></div>
        <div class="card">
          <span class="tag" id="tag-tema"></span>
          <div class="contexto oculto" id="contexto"></div>
          <div class="enunciado" id="enunciado"></div>
          <div class="opcoes" id="opcoes"></div>
          <div class="comentario oculto" id="comentario">
            <div class="titulo">Gabarito comentado</div>
            <div id="comentario-texto"></div>
          </div>
          <div class="rodape-quiz">
            <button class="secundario" id="btn-encerrar">Encerrar</button>
            <button class="primario oculto" id="btn-proxima">Proxima</button>
          </div>
        </div>
      </div>

      <div id="quiz-fim" class="card oculto">
        <div class="placar" id="placar"></div>
        <div class="placar-sub" id="placar-sub"></div>
        <table id="tabela-resultado"></table>
        <div class="linha" style="margin-top:20px">
          <button class="primario" id="btn-novo">Novo simulado</button>
          <button class="secundario" id="btn-refazer">Refazer os erros</button>
        </div>
      </div>
    </section>
  </main>
</div>

<script>
const BANCO = __BANCO_JSON__;
const SECOES = __SECOES_JSON__;
const CHAVE = "app-petrobras-v1";

const $ = (id) => document.getElementById(id);
const temas = [...new Set(BANCO.map(q => q.tema))];

/* ---------------- estado persistente ---------------- */
function lerEstado() {
  try { return JSON.parse(localStorage.getItem(CHAVE)) || { stats: {}, tema: "auto" }; }
  catch (e) { return { stats: {}, tema: "auto" }; }
}
function gravarEstado(e) { try { localStorage.setItem(CHAVE, JSON.stringify(e)); } catch (err) {} }
let estado = lerEstado();

function registrar(n, certo) {
  const s = estado.stats[n] || { c: 0, e: 0 };
  if (certo) s.c++; else s.e++;
  s.ultimo = certo ? 1 : 0;
  estado.stats[n] = s;
  gravarEstado(estado);
}
const questoesErradas = () =>
  BANCO.filter(q => estado.stats[q.n] && estado.stats[q.n].ultimo === 0);
const questoesIneditas = () => BANCO.filter(q => !estado.stats[q.n]);

/* ---------------- tema claro/escuro ---------------- */
function aplicarTema() {
  const escuro = estado.tema === "escuro" ||
    (estado.tema === "auto" && matchMedia("(prefers-color-scheme: dark)").matches);
  document.documentElement.dataset.tema = escuro ? "escuro" : "claro";
}
$("btn-tema").onclick = () => {
  estado.tema = document.documentElement.dataset.tema === "escuro" ? "claro" : "escuro";
  gravarEstado(estado); aplicarTema();
};
aplicarTema();

/* ---------------- navegacao ---------------- */
const VIEWS = [
  { id: "inicio", rotulo: "Inicio", ico: "⌂" },
  ...SECOES.map(s => ({ id: s.id, rotulo: s.rotulo, ico: "▤" })),
  { id: "quiz", rotulo: "Simulado", ico: "✎" },
];

$("menu").innerHTML = VIEWS.map(v =>
  `<button data-view="${v.id}"><span class="ico">${v.ico}</span>${v.rotulo}</button>`).join("");

const painel = document.querySelector("aside");
function fecharMenu() { painel.classList.remove("aberta"); $("fundo").classList.remove("ativo"); }
$("btn-menu").onclick = () => {
  const abrindo = !painel.classList.contains("aberta");
  painel.classList.toggle("aberta", abrindo);
  $("fundo").classList.toggle("ativo", abrindo);
};
$("fundo").onclick = fecharMenu;
painel.addEventListener("click", (ev) => { if (ev.target.tagName === "A") fecharMenu(); });

function abrir(id) {
  fecharMenu();
  document.querySelectorAll(".view").forEach(v => v.classList.toggle("ativa", v.id === "view-" + id));
  document.querySelectorAll("#menu button").forEach(b => b.classList.toggle("ativo", b.dataset.view === id));
  const doc = SECOES.find(s => s.id === id);
  $("sub-indice").innerHTML = doc
    ? `<h4>Neste documento</h4>` + doc.secoes.map(s => `<a href="#${s[0]}">${s[1]}</a>`).join("")
    : "";
  if (id === "inicio") atualizarPainel();
  fecharBusca();
  window.scrollTo({ top: 0 });
}
document.querySelectorAll("#menu button").forEach(b => b.onclick = () => abrir(b.dataset.view));

/* ---------------- painel de progresso ---------------- */
function atualizarPainel() {
  const ns = Object.keys(estado.stats);
  const respondidas = ns.length;
  let certas = 0, total = 0;
  ns.forEach(n => { certas += estado.stats[n].c; total += estado.stats[n].c + estado.stats[n].e; });
  $("ind-respondidas").textContent = respondidas;
  $("ind-acerto").textContent = total ? Math.round((certas / total) * 100) + "%" : "-";
  $("ind-erros").textContent = questoesErradas().length;
  $("ind-total").textContent = BANCO.length;
  $("frase-progresso").textContent = respondidas
    ? `Voce ja passou por ${respondidas} das ${BANCO.length} questoes do banco.`
    : "Comece por um simulado rapido ou leia o guia de conceitos.";

  const porTema = {};
  BANCO.forEach(q => {
    const s = estado.stats[q.n];
    if (!s) return;
    porTema[q.tema] = porTema[q.tema] || { c: 0, t: 0 };
    porTema[q.tema].c += s.c;
    porTema[q.tema].t += s.c + s.e;
  });
  const linhas = Object.entries(porTema)
    .sort((a, b) => (a[1].c / a[1].t) - (b[1].c / b[1].t))
    .map(([tema, d]) => {
      const p = Math.round((d.c / d.t) * 100);
      const cor = p >= 70 ? "var(--acento)" : p >= 50 ? "var(--destaque)" : "var(--erro)";
      return `<tr><td>${tema}</td>
        <td style="width:110px"><div class="medidor"><div style="width:${p}%;background:${cor}"></div></div></td>
        <td class="num" style="width:64px">${p}%</td></tr>`;
    }).join("");
  $("tabela-progresso").innerHTML = linhas
    ? `<div class="tabela"><table><thead><tr><th>Tema</th><th>Desempenho</th><th class="num">%</th></tr></thead><tbody>${linhas}</tbody></table></div>`
    : `<p style="color:var(--suave)">Responda algumas questoes para ver seu desempenho por tema.</p>`;
}

$("btn-zerar").onclick = () => {
  if (!confirm("Isso apaga todo o seu historico de respostas. Continuar?")) return;
  estado.stats = {}; gravarEstado(estado); atualizarPainel();
};

/* ---------------- quiz ---------------- */
let fila = [], indice = 0, acertos = 0, respondida = false, porTemaRodada = {}, errosRodada = [];

$("lista-temas").innerHTML = temas.map(t =>
  `<label class="tema-item"><input type="checkbox" value="${t.replace(/"/g, "&quot;")}" checked>
   <span>${t}</span><span class="qtd">${BANCO.filter(q => q.tema === t).length}</span></label>`).join("");

const embaralhar = (l) => {
  const c = [...l];
  for (let i = c.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [c[i], c[j]] = [c[j], c[i]]; }
  return c;
};

function iniciar(questoes) {
  if (!questoes.length) { alert("Nenhuma questao atende a esses filtros."); return; }
  fila = questoes; indice = 0; acertos = 0; porTemaRodada = {}; errosRodada = [];
  abrir("quiz");
  $("quiz-setup").classList.add("oculto");
  $("quiz-fim").classList.add("oculto");
  $("quiz-jogo").classList.remove("oculto");
  mostrar();
}

function mostrar() {
  respondida = false;
  const q = fila[indice];
  $("tag-tema").textContent = `${q.tema} · Q${q.n}`;
  $("enunciado").innerHTML = q.enunciado;
  const ctx = $("contexto");
  if (q.contexto) { ctx.innerHTML = q.contexto; ctx.classList.remove("oculto"); }
  else ctx.classList.add("oculto");
  $("opcoes").innerHTML = q.alternativas.map(a =>
    `<button class="alt" data-letra="${a.letra}"><span class="letra">${a.letra}</span><span>${a.texto}</span></button>`).join("");
  document.querySelectorAll("#opcoes .alt").forEach(b => b.onclick = () => responder(b.dataset.letra));
  $("comentario").classList.add("oculto");
  $("btn-proxima").classList.add("oculto");
  $("btn-proxima").textContent = indice === fila.length - 1 ? "Ver resultado" : "Proxima";
  atualizarStatus();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function atualizarStatus() {
  $("status-pos").textContent = `Questao ${indice + 1} de ${fila.length}`;
  const vistas = indice + (respondida ? 1 : 0);
  $("status-acertos").textContent = vistas
    ? `${acertos}/${vistas} · ${Math.round((acertos / vistas) * 100)}%` : "";
  $("progresso").style.width = `${(vistas / fila.length) * 100}%`;
}

function responder(letra) {
  if (respondida) return;
  respondida = true;
  const q = fila[indice];
  const certo = letra === q.correta;
  porTemaRodada[q.tema] = porTemaRodada[q.tema] || { c: 0, t: 0 };
  porTemaRodada[q.tema].t++;
  if (certo) { acertos++; porTemaRodada[q.tema].c++; } else errosRodada.push(q.n);
  registrar(q.n, certo);
  document.querySelectorAll("#opcoes .alt").forEach(b => {
    b.disabled = true;
    if (b.dataset.letra === q.correta) b.classList.add("certa");
    else if (b.dataset.letra === letra) b.classList.add("errada");
  });
  $("comentario-texto").innerHTML = `<strong>Resposta: ${q.correta}</strong> &mdash; ${q.comentario}`;
  $("comentario").classList.remove("oculto");
  $("btn-proxima").classList.remove("oculto");
  atualizarStatus();
}

function proxima() { if (indice < fila.length - 1) { indice++; mostrar(); } else finalizar(); }

function finalizar() {
  $("quiz-jogo").classList.add("oculto");
  $("quiz-fim").classList.remove("oculto");
  const vistas = Object.values(porTemaRodada).reduce((a, d) => a + d.t, 0) || 1;
  $("placar").textContent = Math.round((acertos / vistas) * 100) + "%";
  $("placar-sub").textContent = `${acertos} de ${vistas} questoes corretas`;
  const linhas = Object.entries(porTemaRodada)
    .sort((a, b) => (a[1].c / a[1].t) - (b[1].c / b[1].t))
    .map(([tema, d]) => {
      const p = Math.round((d.c / d.t) * 100);
      const cor = p >= 70 ? "var(--acento)" : p >= 50 ? "var(--destaque)" : "var(--erro)";
      return `<tr><td>${tema}</td>
        <td style="width:110px"><div class="medidor"><div style="width:${p}%;background:${cor}"></div></div></td>
        <td class="num" style="width:70px">${d.c}/${d.t}</td></tr>`;
    }).join("");
  $("tabela-resultado").innerHTML =
    `<thead><tr><th>Tema</th><th>Desempenho</th><th class="num">Acertos</th></tr></thead><tbody>${linhas}</tbody>`;
  $("btn-refazer").disabled = errosRodada.length === 0;
  $("btn-refazer").textContent = `Refazer os ${errosRodada.length} erro(s)`;
  window.scrollTo({ top: 0, behavior: "smooth" });
}

$("btn-iniciar").onclick = () => {
  const sel = [...document.querySelectorAll("#lista-temas input:checked")].map(e => e.value);
  let q = BANCO.filter(x => sel.includes(x.tema));
  const filtro = $("filtro").value;
  if (filtro === "ineditas") q = q.filter(x => !estado.stats[x.n]);
  if (filtro === "erradas") q = q.filter(x => estado.stats[x.n] && estado.stats[x.n].ultimo === 0);
  q = $("ordem").value === "aleatoria" ? embaralhar(q) : q.sort((a, b) => a.n - b.n);
  const lim = parseInt($("qtd").value, 10);
  iniciar(lim > 0 ? q.slice(0, lim) : q);
};
$("btn-proxima").onclick = proxima;
$("btn-encerrar").onclick = finalizar;
$("btn-novo").onclick = () => {
  $("quiz-fim").classList.add("oculto");
  $("quiz-setup").classList.remove("oculto");
};
$("btn-refazer").onclick = () => iniciar(embaralhar(BANCO.filter(q => errosRodada.includes(q.n))));
$("btn-todos").onclick = () => document.querySelectorAll("#lista-temas input").forEach(e => e.checked = true);
$("btn-nenhum").onclick = () => document.querySelectorAll("#lista-temas input").forEach(e => e.checked = false);
$("btn-rapido").onclick = () => iniciar(embaralhar(BANCO).slice(0, 20));
$("btn-montar").onclick = () => { abrir("quiz"); $("quiz-setup").classList.remove("oculto");
  $("quiz-jogo").classList.add("oculto"); $("quiz-fim").classList.add("oculto"); };
$("btn-revisar-erros").onclick = () => {
  const e = questoesErradas();
  if (!e.length) { alert("Voce nao tem erros pendentes. Faca um simulado primeiro."); return; }
  iniciar(embaralhar(e));
};

document.addEventListener("keydown", (ev) => {
  if (!$("view-quiz").classList.contains("ativa") || $("quiz-jogo").classList.contains("oculto")) return;
  if (document.activeElement === $("campo-busca")) return;
  const t = ev.key.toUpperCase();
  if ("ABCDE".includes(t) && t.length === 1 && !respondida) responder(t);
  if ((ev.key === "Enter" || ev.key === " ") && respondida) { ev.preventDefault(); proxima(); }
});

/* ---------------- busca ---------------- */
const semAcento = (s) => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();

/* indice de conteudo: cada titulo do documento com o texto que vem abaixo dele */
const indiceConteudo = [];
SECOES.forEach(s => {
  const secao = document.getElementById("view-" + s.id);
  if (!secao) return;
  let atual = null;
  secao.querySelectorAll("h1, h2, h3, p, li, td, blockquote").forEach(el => {
    if (/^H[123]$/.test(el.tagName)) {
      atual = { doc: s.id, rotulo: s.rotulo, id: el.id, titulo: el.textContent, texto: "" };
      indiceConteudo.push(atual);
    } else if (atual) {
      atual.texto += " " + el.textContent;
    }
  });
});

function trecho(texto, termo) {
  const pos = semAcento(texto).indexOf(termo);
  if (pos < 0) return texto.slice(0, 160).trim() + "...";
  const ini = Math.max(0, pos - 80);
  return (ini > 0 ? "..." : "") + texto.slice(ini, pos + 130).trim() + "...";
}

function fecharBusca() { $("resultados").classList.remove("aberta"); }

$("campo-busca").addEventListener("input", (ev) => {
  const termo = semAcento(ev.target.value.trim());
  if (termo.length < 2) { fecharBusca(); return; }

  const titulos = indiceConteudo
    .filter(t => semAcento(t.titulo + " " + t.texto).includes(termo))
    .slice(0, 8);
  const questoes = BANCO.filter(q =>
    semAcento(q.enunciado + " " + q.comentario + " " + q.tema).includes(termo)).slice(0, 25);

  const destacar = (txt) => txt.replace(
    new RegExp("(" + ev.target.value.trim().replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "gi"),
    "<mark>$1</mark>");

  const blocoTitulos = titulos.length ? `<h3>No conteudo</h3>` + titulos.map(t =>
    `<div class="resultado" data-doc="${t.doc}" data-ancora="${t.id}">
       <div class="meta">${t.rotulo}</div><div><strong>${destacar(t.titulo)}</strong></div>
       <div style="color:var(--suave);font-size:.9rem">${destacar(trecho(t.texto, termo))}</div>
     </div>`).join("") : "";

  const blocoQuestoes = questoes.length ? `<h3>Questoes (${questoes.length})</h3>` + questoes.map(q =>
    `<div class="resultado q" data-n="${q.n}">
       <div class="meta">${q.tema} · Q${q.n} · clique para ver o gabarito</div>
       <div>${destacar(q.enunciado)}</div>
       <div class="resposta"><strong>Resposta: ${q.correta}</strong> &mdash; ${q.comentario}</div>
     </div>`).join("") : "";

  $("resultados-interno").innerHTML = (blocoTitulos + blocoQuestoes) ||
    `<p style="color:var(--suave)">Nada encontrado para <strong>${ev.target.value}</strong>.</p>`;
  $("resultados").classList.add("aberta");

  document.querySelectorAll(".resultado.q").forEach(r =>
    r.onclick = () => r.classList.toggle("aberto"));
  document.querySelectorAll(".resultado[data-doc]").forEach(r =>
    r.onclick = () => {
      abrir(r.dataset.doc);
      const alvo = document.getElementById(r.dataset.ancora);
      if (alvo) setTimeout(() => alvo.scrollIntoView({ behavior: "smooth", block: "start" }), 60);
    });
});

document.addEventListener("keydown", (ev) => {
  if (ev.key === "Escape") { fecharBusca(); $("campo-busca").blur(); }
  if (ev.key === "/" && document.activeElement !== $("campo-busca")) {
    ev.preventDefault(); $("campo-busca").focus();
  }
});

/* ---------------- funcionamento offline no celular ---------------- */
if ("serviceWorker" in navigator && location.protocol.startsWith("http")) {
  navigator.serviceWorker.register("sw.js").catch(() => {});
}

abrir("inicio");
</script>
</body>
</html>
"""


def _png(caminho: str, lado: int, pixels: list[bytes]) -> None:
    """Escreve um PNG RGBA sem dependencias externas."""
    bruto = b"".join(b"\x00" + linha for linha in pixels)

    def bloco(tipo: bytes, dados: bytes) -> bytes:
        return (
            struct.pack(">I", len(dados))
            + tipo
            + dados
            + struct.pack(">I", zlib.crc32(tipo + dados) & 0xFFFFFFFF)
        )

    cabecalho = struct.pack(">IIBBBBB", lado, lado, 8, 6, 0, 0, 0)
    with open(caminho, "wb") as arquivo:
        arquivo.write(
            b"\x89PNG\r\n\x1a\n"
            + bloco(b"IHDR", cabecalho)
            + bloco(b"IDAT", zlib.compress(bruto, 9))
            + bloco(b"IEND", b"")
        )


def gerar_icone(caminho: str, lado: int) -> None:
    """Desenha uma engrenagem branca sobre quadrado arredondado verde."""
    fundo = (0, 145, 90)
    amostra = 2  # supersampling para suavizar as bordas
    centro = lado / 2
    raio_canto = lado * 0.22
    raio_externo = lado * 0.37
    raio_base = lado * 0.29
    raio_furo = lado * 0.13
    dentes = 8

    def dentro_do_quadrado(x: float, y: float) -> bool:
        dx = max(abs(x - centro) - (centro - raio_canto), 0.0)
        dy = max(abs(y - centro) - (centro - raio_canto), 0.0)
        return dx * dx + dy * dy <= raio_canto * raio_canto

    def dentro_da_engrenagem(x: float, y: float) -> bool:
        dx, dy = x - centro, y - centro
        raio = math.hypot(dx, dy)
        if raio < raio_furo:
            return False
        fase = (math.atan2(dy, dx) / (2 * math.pi) * dentes) % 1.0
        limite = raio_externo if fase < 0.5 else raio_base
        return raio <= limite

    linhas: list[bytes] = []
    for y in range(lado):
        linha = bytearray()
        for x in range(lado):
            opacidade = 0
            branco = 0
            for sy in range(amostra):
                for sx in range(amostra):
                    px = x + (sx + 0.5) / amostra
                    py = y + (sy + 0.5) / amostra
                    if dentro_do_quadrado(px, py):
                        opacidade += 1
                        if dentro_da_engrenagem(px, py):
                            branco += 1
            total = amostra * amostra
            if opacidade == 0:
                linha += bytes((0, 0, 0, 0))
                continue
            mistura = branco / opacidade
            cor = tuple(
                round(componente + (255 - componente) * mistura) for componente in fundo
            )
            linha += bytes((*cor, round(255 * opacidade / total)))
        linhas.append(bytes(linha))

    _png(caminho, lado, linhas)


MANIFESTO = {
    "name": "Estudos Petrobras / Transpetro - Engenharia Mecanica",
    "short_name": "Estudos",
    "description": "Guia de conceitos, 140 questoes comentadas e simulado offline",
    "start_url": "./index.html",
    "scope": "./",
    "display": "standalone",
    "orientation": "portrait-primary",
    "background_color": "#f4f6f8",
    "theme_color": "#00915a",
    "icons": [
        {"src": "icone-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "icone-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "icone-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}

SERVICE_WORKER = """/* Cache offline do aplicativo de estudos. Gerado por gerar_app.py. */
const CACHE = "estudos-petrobras-__VERSAO__";
const ARQUIVOS = ["./", "./index.html", "./manifest.json", "./icone-192.png", "./icone-512.png"];

self.addEventListener("install", (ev) => {
  ev.waitUntil(caches.open(CACHE).then((c) => c.addAll(ARQUIVOS)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (ev) => {
  ev.waitUntil(
    caches.keys()
      .then((chaves) => Promise.all(chaves.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (ev) => {
  if (ev.request.method !== "GET") return;
  ev.respondWith(
    caches.match(ev.request).then((resposta) =>
      resposta || fetch(ev.request).then((rede) => {
        const copia = rede.clone();
        caches.open(CACHE).then((c) => c.put(ev.request, copia)).catch(() => {});
        return rede;
      }).catch(() => caches.match("./index.html"))
    )
  );
});
"""


def gerar_arquivos_pwa(html_app: str) -> None:
    """Cria manifest, service worker e icones para uso no celular."""
    versao = hashlib.sha1(html_app.encode("utf-8")).hexdigest()[:8]

    with open(os.path.join(DIRETORIO, "manifest.json"), "w", encoding="utf-8") as arquivo:
        json.dump(MANIFESTO, arquivo, ensure_ascii=False, indent=2)

    with open(os.path.join(DIRETORIO, "sw.js"), "w", encoding="utf-8") as arquivo:
        arquivo.write(SERVICE_WORKER.replace("__VERSAO__", versao))

    for lado in (192, 512):
        destino = os.path.join(DIRETORIO, f"icone-{lado}.png")
        if not os.path.exists(destino):
            gerar_icone(destino, lado)
            print(f"  icone-{lado}.png criado")

    print(f"  manifest.json e sw.js atualizados (versao {versao})")


def main() -> None:
    banco = montar_banco()
    banco.sort(key=lambda q: q["n"])

    partes: list[str] = []
    secoes_meta: list[dict] = []

    for indice, (nome, rotulo, _descricao) in enumerate(DOCUMENTOS, start=1):
        caminho = os.path.join(DIRETORIO, nome)
        if not os.path.exists(caminho):
            print(f"  ! {nome} nao encontrado")
            continue
        with open(caminho, encoding="utf-8") as arquivo:
            md = arquivo.read()

        ident = f"doc{indice}"
        corpo, secoes = converter(md, ident)
        partes.append(f"<section class='view card' id='view-{ident}'>{corpo}</section>")
        secoes_meta.append(
            {"id": ident, "rotulo": rotulo, "secoes": [[s[0], s[1]] for s in secoes]}
        )
        print(f"  {nome}: {len(secoes)} secoes")

    pagina = TEMPLATE.replace("__DOCUMENTOS__", "\n".join(partes))
    pagina = pagina.replace("__BANCO_JSON__", json.dumps(banco, ensure_ascii=False))
    pagina = pagina.replace("__SECOES_JSON__", json.dumps(secoes_meta, ensure_ascii=False))

    for destino in (SAIDA, os.path.join(DIRETORIO, "index.html")):
        with open(destino, "w", encoding="utf-8") as arquivo:
            arquivo.write(pagina)

    gerar_arquivos_pwa(pagina)

    tamanho = os.path.getsize(SAIDA) / 1024
    print(f"\nAplicativo gerado: app.html e index.html ({tamanho:.0f} KB cada)")
    print(f"{len(banco)} questoes + {len(secoes_meta)} documentos em um unico arquivo.")


if __name__ == "__main__":
    main()
