# Estudos — Petrobras / Transpetro — Engenharia Mecânica

Material de estudo para concurso público na área de Engenharia Mecânica
(banca de referência: Cesgranrio): guia de conceitos, 140 questões comentadas,
12 problemas discursivos resolvidos e simulado interativo.

**Aplicativo:** https://carlosjunior2215.github.io/estudos-petrobras/

Funciona offline depois do primeiro acesso e pode ser instalado na tela inicial
do celular.

## Conteúdo

| Bloco | Tema | Questões |
|---|---|---|
| 1 | Resistência dos Materiais | 5 |
| 2 | Mecânica dos Fluidos | 5 |
| 3 | Termodinâmica e Ciclos | 5 |
| 4 | Transferência de Calor e Trocadores | 5 |
| 5 | Materiais e Tratamentos Térmicos | 5 |
| 6 | Soldagem e Ensaios Não Destrutivos | 5 |
| 7 | Vasos de Pressão, Caldeiras e NR-13 | 5 |
| 8 | Tubulações, Válvulas e Corrosão | 5 |
| 9 | Máquinas de Fluxo | 5 |
| 10 | Elementos de Máquinas e Lubrificação | 5 |
| 11 | Manutenção, Confiabilidade e Vibração | 5 |
| 12 | Vasos de Pressão e Caldeiras — aprofundamento | 25 |
| 13 | Máquinas de Fluxo — aprofundamento | 25 |
| 14 | Tubulações, Isométricos e Especificação de Material | 12 |
| 15 | SMS e Segurança de Processo | 12 |
| 16 | Inglês Técnico | 11 |

## Como o projeto é organizado

Os arquivos Markdown são a **fonte única da verdade**; o HTML é sempre gerado.

| Arquivo | Papel |
|---|---|
| `guia-conceitos.md` | Explicação conceitual de cada tema |
| `banco-questoes-engenharia-mecanica.md` | Questões Q1 a Q55 |
| `banco-questoes-parte-2.md` | Questões Q56 a Q140 |
| `questoes-discursivas-resolvidas.md` | 12 problemas de cálculo |
| `gerar_app.py` | Gera `index.html` / `app.html`, manifest, service worker e ícones |
| `gerar_quiz.py` | Gera `quiz.html` (versão só do simulado) |
| `gerar_apostila.py` | Gera `apostila.html` (versão só de leitura) |

## Acrescentando questões

1. Edite o `.md` correspondente, seguindo o formato existente:

```markdown
**Q141.** Enunciado da questão

- (A) alternativa
- (B) alternativa
```

e o gabarito na seção `### Gabarito comentado` do bloco:

```markdown
**Q141 — (B).** Comentário explicando a resposta.
```

2. Regenere o aplicativo:

```bash
python gerar_app.py
```

3. Publique:

```bash
git add . && git commit -m "novas questões" && git push
```
