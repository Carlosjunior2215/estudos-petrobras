# Banco de Questões — Engenharia Mecânica
## Petrobras / Transpetro — Conhecimentos Específicos (estilo Cesgranrio)

> **Como usar:** cada bloco tem 5 questões seguidas do gabarito comentado. Tente
> resolver o bloco inteiro antes de olhar as respostas. Anote os erros por tema —
> a banca repete muito os mesmos assuntos (vasos de pressão, bombas, soldagem,
> materiais e manutenção).

**Índice**

1. [Resistência dos Materiais](#1-resistência-dos-materiais)
2. [Mecânica dos Fluidos](#2-mecânica-dos-fluidos)
3. [Termodinâmica e Ciclos](#3-termodinâmica-e-ciclos)
4. [Transferência de Calor e Trocadores](#4-transferência-de-calor-e-trocadores)
5. [Materiais e Tratamentos Térmicos](#5-materiais-e-tratamentos-térmicos)
6. [Soldagem e Ensaios Não Destrutivos](#6-soldagem-e-ensaios-não-destrutivos)
7. [Vasos de Pressão, Caldeiras e NR-13](#7-vasos-de-pressão-caldeiras-e-nr-13)
8. [Tubulações, Válvulas e Corrosão](#8-tubulações-válvulas-e-corrosão)
9. [Máquinas de Fluxo (Bombas, Compressores, Turbinas)](#9-máquinas-de-fluxo)
10. [Elementos de Máquinas e Lubrificação](#10-elementos-de-máquinas-e-lubrificação)
11. [Manutenção, Confiabilidade e Vibração](#11-manutenção-confiabilidade-e-vibração)

---

## 1. Resistência dos Materiais

**Q1.** Uma coluna de aço bi-rotulada tem comprimento de 2 m, módulo de elasticidade
E = 200 GPa e momento de inércia mínimo I = 2 × 10⁻⁶ m⁴. A carga crítica de
flambagem de Euler, em kN, vale aproximadamente:

- (A) 247
- (B) 493
- (C) 987
- (D) 1974
- (E) 3948

**Q2.** Um eixo maciço de 50 mm de diâmetro transmite um torque de 1.000 N·m. A
máxima tensão de cisalhamento na seção, em MPa, é aproximadamente:

- (A) 20,4
- (B) 32,6
- (C) 40,7
- (D) 81,5
- (E) 163,0

**Q3.** Um vaso cilíndrico de parede fina tem diâmetro interno de 2.000 mm,
espessura de 20 mm e opera a 2 MPa. As tensões circunferencial e longitudinal,
em MPa, valem respectivamente:

- (A) 50 e 100
- (B) 100 e 50
- (C) 100 e 100
- (D) 200 e 100
- (E) 25 e 50

**Q4.** Sobre os critérios de falha para materiais dúcteis, é correto afirmar que:

- (A) o critério de Rankine (máxima tensão normal) é o mais indicado para aços estruturais
- (B) o critério de Tresca é menos conservador que o de von Mises
- (C) o critério de von Mises baseia-se na energia de distorção e, no estado plano, resulta em uma elipse
- (D) para cisalhamento puro, Tresca e von Mises fornecem exatamente o mesmo limite
- (E) o critério de Mohr-Coulomb é o adotado como padrão para materiais dúcteis isotrópicos

**Q5.** No projeto à fadiga de um componente sob tensão média não nula, o critério
de Goodman modificado relaciona:

- (A) a tensão alternada com o limite de escoamento apenas
- (B) a tensão alternada com o limite de resistência à fadiga e a tensão média com o limite de resistência à tração
- (C) a tensão máxima com a tensão de ruptura em cisalhamento
- (D) o número de ciclos com a temperatura de operação
- (E) a tenacidade à fratura com o tamanho crítico de trinca

### Gabarito comentado — Bloco 1

**Q1 — (C).** P_cr = π²EI/L_e². Bi-rotulada ⇒ L_e = L = 2 m.
π² × 200×10⁹ × 2×10⁻⁶ = 3,948×10⁶; dividindo por 4 ⇒ **987 kN**.
*Atenção aos coeficientes de flambagem: bi-rotulada L_e = L; engastada-livre
L_e = 2L; bi-engastada L_e = 0,5L; engastada-rotulada L_e ≈ 0,7L.*

**Q2 — (C).** τ_máx = 16T/(πd³) = 16 × 1.000 / (π × 0,05³) = 16.000/3,927×10⁻⁴ ≈
**40,7 MPa**.

**Q3 — (B).** σ_circunferencial (hoop) = pD/2t = 2 × 2.000/(2 × 20) = 100 MPa.
σ_longitudinal = pD/4t = 50 MPa. A circunferencial é o **dobro** da longitudinal —
por isso o costado de um vaso tende a romper com trinca longitudinal.

**Q4 — (C).** von Mises = energia de distorção; no plano σ1–σ2 é uma elipse, e Tresca
é o hexágono **inscrito** nessa elipse ⇒ Tresca é **mais conservador**. Em
cisalhamento puro, Tresca dá τ_esc = 0,5·S_y e von Mises dá 0,577·S_y (diferença
máxima entre os dois critérios).

**Q5 — (B).** Reta de Goodman: σ_a/S_e + σ_m/S_ut = 1/n. Soderberg troca S_ut por
S_y (mais conservador); Gerber usa parábola (menos conservador).

---

## 2. Mecânica dos Fluidos

**Q6.** Água (ν = 1×10⁻⁶ m²/s) escoa a 2 m/s em tubo de 50 mm de diâmetro interno.
O número de Reynolds e o regime são:

- (A) 1×10⁴ — laminar
- (B) 1×10⁵ — turbulento
- (C) 1×10⁵ — laminar
- (D) 2×10³ — transição
- (E) 1×10⁶ — turbulento

**Q7.** Sobre a perda de carga distribuída calculada pela equação de Darcy-Weisbach,
h_f = f·(L/D)·(V²/2g), é correto afirmar:

- (A) no regime laminar, f depende apenas da rugosidade relativa
- (B) no regime turbulento plenamente desenvolvido (rugoso), f independe do número de Reynolds
- (C) f é sempre igual a 64/Re
- (D) a perda de carga é inversamente proporcional ao comprimento do trecho
- (E) o diagrama de Moody relaciona f exclusivamente com a viscosidade

**Q8.** Uma bomba succiona água a 25 °C (p_v ≈ 3,2 kPa) de um reservatório aberto
situado 3 m **abaixo** do seu eixo. A perda de carga na sucção é de 1,5 m e a
pressão atmosférica equivale a 10,33 m.c.a. O NPSH disponível, em metros, é
aproximadamente:

- (A) 3,5
- (B) 4,8
- (C) 5,5
- (D) 7,0
- (E) 8,8

**Q9.** O fenômeno do golpe de aríete em uma linha de líquido:

- (A) só ocorre em escoamento laminar
- (B) é agravado pelo fechamento lento de válvulas
- (C) tem sua sobrepressão estimada por Δp = ρ·c·ΔV, sendo c a celeridade da onda
- (D) é eliminado com o aumento do diâmetro da tubulação
- (E) independe do módulo de elasticidade do material do tubo

**Q10.** Em relação à equação de Bernoulli, sua aplicação exige que o escoamento seja:

- (A) permanente, incompressível, sem atrito e ao longo de uma mesma linha de corrente
- (B) transiente, compressível e rotacional
- (C) permanente e com troca de calor com o meio
- (D) turbulento, com fluido não newtoniano
- (E) permanente, com viscosidade elevada e alta perda de carga

### Gabarito comentado — Bloco 2

**Q6 — (B).** Re = V·D/ν = 2 × 0,05 / 1×10⁻⁶ = **1×10⁵**. Para tubos: Re < 2.000
laminar; 2.000–4.000 transição; > 4.000 turbulento.

**Q7 — (B).** Laminar: f = 64/Re (independe da rugosidade). Turbulento rugoso
("zona de turbulência completa"): as curvas do Moody ficam horizontais, f = f(ε/D)
apenas. h_f é **diretamente** proporcional a L.

**Q8 — (C).** NPSH_d = (p_atm − p_v)/γ − h_geo(sucção negativa) − h_f =
10,33 − 0,32 − 3,0 − 1,5 ≈ **5,5 m**. Regra prática de projeto: NPSH_d ≥ NPSH_r + 0,5 m
(ou margem de 1,1×). Se NPSH_d < NPSH_r ⇒ **cavitação**.

**Q9 — (C).** Fórmula de Joukowsky. O fechamento **rápido** (menor que o tempo de
retorno da onda, 2L/c) é o caso crítico. A celeridade depende do módulo de
elasticidade do fluido **e** do tubo — tubos mais flexíveis reduzem c e a sobrepressão.

**Q10 — (A).** Bernoulli é a conservação de energia mecânica para fluido ideal,
incompressível, em regime permanente, sem atrito, ao longo de uma linha de corrente.

---

## 3. Termodinâmica e Ciclos

**Q11.** Uma máquina térmica opera entre 527 °C e 27 °C. O rendimento máximo
teórico é:

- (A) 37,5 %
- (B) 50,0 %
- (C) 62,5 %
- (D) 75,0 %
- (E) 94,9 %

**Q12.** Um ciclo de refrigeração ideal opera entre −3 °C e 27 °C. O COP de Carnot é:

- (A) 3
- (B) 6
- (C) 9
- (D) 10
- (E) 12

**Q13.** No ciclo Rankine com reaquecimento, o principal objetivo do reaquecimento é:

- (A) reduzir a pressão de condensação
- (B) elevar o título do vapor na saída da turbina, reduzindo a erosão das palhetas
- (C) diminuir o trabalho da bomba
- (D) eliminar a necessidade do condensador
- (E) aumentar a vazão mássica sem alterar a potência

**Q14.** No ciclo Brayton de uma turbina a gás, o uso de um regenerador é vantajoso
quando:

- (A) a razão de pressão é muito alta
- (B) a temperatura dos gases de exaustão é **maior** que a do ar na saída do compressor
- (C) o compressor opera com resfriamento intermediário obrigatório
- (D) o ciclo é fechado e opera com vapor d'água
- (E) a turbina opera em carga parcial abaixo de 20 %

**Q15.** A Segunda Lei da Termodinâmica, no enunciado de Kelvin-Planck, estabelece
que é impossível:

- (A) transferir calor de um corpo frio para um quente
- (B) construir uma máquina que opere em ciclo e converta integralmente calor em trabalho
- (C) a entropia de um sistema isolado diminuir localmente
- (D) atingir o zero absoluto em número finito de etapas
- (E) haver processos reversíveis na natureza

### Gabarito comentado — Bloco 3

**Q11 — (C).** η = 1 − T_f/T_q com **temperaturas absolutas**: 1 − 300/800 = **0,625**.
Erro clássico: usar °C.

**Q12 — (C).** COP_ref = T_f/(T_q − T_f) = 270/(300 − 270) = **9**. Para bomba de
calor, COP_BC = T_q/(T_q − T_f) = COP_ref + 1 = 10.

**Q13 — (B).** O reaquecimento expande o vapor em dois estágios, mantendo o título
acima de ~0,88–0,90 na exaustão. Ganho de rendimento é secundário; o motivo
dominante é proteger as palhetas do último estágio.

**Q14 — (B).** O regenerador aquece o ar comprimido com os gases de escape. Isso só
faz sentido se T_escape > T_saída do compressor — ou seja, em **razões de pressão
baixas**. Com razão de pressão alta, o regenerador passa a prejudicar o ciclo.

**Q15 — (B).** Kelvin-Planck ⇒ nenhuma máquina térmica tem rendimento 100 %;
Clausius ⇒ calor não flui espontaneamente do frio para o quente (a alternativa A
está errada porque *com trabalho externo* isso ocorre — é o refrigerador).

---

## 4. Transferência de Calor e Trocadores

**Q16.** Em um trocador de calor, o fluido quente entra a 100 °C e sai a 60 °C; o
frio entra a 20 °C e sai a 50 °C, em **contracorrente**. A MLDT (LMTD), em °C, é
aproximadamente:

- (A) 30,0
- (B) 40,0
- (C) 44,8
- (D) 45,0
- (E) 50,0

**Q17.** Sobre os mecanismos de transferência de calor, é correto afirmar:

- (A) a condução em regime permanente numa parede plana é proporcional à espessura
- (B) o número de Nusselt representa a razão entre transferência convectiva e condutiva no fluido
- (C) a radiação depende linearmente da temperatura absoluta
- (D) o número de Prandtl relaciona forças de inércia e viscosas
- (E) na convecção natural, o número de Reynolds é o parâmetro dominante

**Q18.** O fator de incrustação (fouling factor) em um trocador de calor casco e tubos:

- (A) aumenta o coeficiente global de troca U
- (B) é uma resistência térmica adicional que reduz U ao longo da campanha
- (C) é considerado apenas em trocadores de placas
- (D) só ocorre no lado do casco
- (E) é desprezível em serviços com água de resfriamento

**Q19.** Em um trocador casco e tubos, as chicanas (baffles) do casco têm como
função principal:

- (A) sustentar o espelho fixo
- (B) direcionar o escoamento transversalmente aos tubos, aumentando a turbulência e o coeficiente de película, além de suportar os tubos
- (C) reduzir a perda de carga do lado do casco
- (D) permitir a expansão térmica diferencial entre casco e tubos
- (E) filtrar particulados do fluido do casco

**Q20.** O método ε-NUT (efetividade–número de unidades de transferência) é preferível
à MLDT quando:

- (A) todas as quatro temperaturas terminais são conhecidas
- (B) as temperaturas de saída são incógnitas (problema de simulação/avaliação)
- (C) o trocador opera em contracorrente pura
- (D) o fluido sofre mudança de fase
- (E) o fator de correção F é igual a 1

### Gabarito comentado — Bloco 4

**Q16 — (C).** Contracorrente: ΔT₁ = 100 − 50 = 50 °C; ΔT₂ = 60 − 20 = 40 °C.
MLDT = (50 − 40)/ln(50/40) = 10/0,2231 ≈ **44,8 °C**. Em correntes paralelas seria
ΔT₁ = 80 e ΔT₂ = 10 ⇒ MLDT ≈ 33,7 °C (contracorrente é sempre mais eficiente).

**Q17 — (B).** Nu = hL/k. Condução: q = kAΔT/L ⇒ **inversamente** proporcional à
espessura. Radiação ∝ T⁴. Pr = ν/α (difusividade de quantidade de movimento /
térmica). Convecção natural ⇒ Grashof/Rayleigh.

**Q18 — (B).** R_f entra em série no cálculo de 1/U. É o motivo de se projetar
área "excedente" (over-surface) e de se programar limpeza química/hidrojato.

**Q19 — (B).** Baffles = turbulência + suporte dos tubos (evitam vibração induzida
por escoamento). Eles **aumentam** a perda de carga no casco. Quem absorve
dilatação diferencial é a junta de expansão do casco ou o cabeçote flutuante /
tubo em U (TEMA tipos S, T, U).

**Q20 — (B).** MLDT exige as quatro temperaturas; ε-NUT resolve diretamente quando
só se conhecem as entradas e as capacidades térmicas (C_min, C_max).

---

## 5. Materiais e Tratamentos Térmicos

**Q21.** No diagrama Fe-C, a reação eutetoide ocorre a 727 °C com 0,77 % de C e
produz:

- (A) ledeburita
- (B) perlita (ferrita + cementita lamelar)
- (C) martensita
- (D) bainita
- (E) austenita retida

**Q22.** O tratamento térmico de **têmpera** seguido de **revenido** em um aço
carbono tem por objetivo:

- (A) obter martensita e, em seguida, aliviar tensões e recuperar tenacidade com pequena perda de dureza
- (B) produzir uma estrutura totalmente ferrítica de baixa dureza
- (C) aumentar simultaneamente dureza e ductilidade ao máximo
- (D) refinar o grão por deformação plástica a frio
- (E) provocar precipitação de carbonetos de cromo nos contornos de grão

**Q23.** A sensitização de aços inoxidáveis austeníticos (tipo AISI 304):

- (A) ocorre no resfriamento rápido a partir de 1.050 °C
- (B) resulta da precipitação de carbonetos de cromo (Cr₂₃C₆) nos contornos de grão na faixa de ~425 a 815 °C, empobrecendo o Cr adjacente e favorecendo corrosão intergranular
- (C) é evitada aumentando-se o teor de carbono
- (D) só ocorre em aços ferríticos
- (E) melhora a resistência à corrosão sob tensão

**Q24.** A corrosão sob tensão (CST) em aços inoxidáveis austeníticos é
tipicamente associada a:

- (A) presença de íons cloreto, tensões de tração e temperatura elevada
- (B) meio alcalino a temperatura ambiente, sem tensões
- (C) atmosfera inerte e tensões compressivas
- (D) presença de níquel acima de 30 %
- (E) exposição a vácuo

**Q25.** O carbono equivalente (CE) pela fórmula do IIW é usado para avaliar:

- (A) a resistência à fluência do material
- (B) a soldabilidade e a tendência à formação de trincas a frio, orientando o pré-aquecimento
- (C) o limite de escoamento a quente
- (D) a condutividade térmica da junta
- (E) a taxa de deposição do eletrodo

### Gabarito comentado — Bloco 5

**Q21 — (B).** Eutetoide: austenita (0,77 %C, 727 °C) → **perlita**. Não confundir
com a reação **eutética** a 1.147 °C e 4,3 %C, que gera **ledeburita**.

**Q22 — (A).** Têmpera = austenitização + resfriamento rápido ⇒ martensita (TCC,
muito dura e frágil). Revenido = reaquecimento controlado ⇒ alívio de tensões,
ganho de tenacidade, ligeira queda de dureza. Cuidado com a **fragilidade de
revenido** (faixas ~250–400 °C e 450–600 °C em aços ligados).

**Q23 — (B).** Soluções: usar grau **L** (baixo carbono: 304L/316L), graus
**estabilizados** com Ti ou Nb (321/347), ou solubilização a ~1.050 °C com
resfriamento rápido.

**Q24 — (A).** O trio clássico da CST: **material suscetível + meio específico
(cloretos) + tensão de tração**. Em meio com H₂S entra a fissuração por
hidrogênio/sulfetos (SSC), regida pela **NACE MR0175 / ISO 15156**.

**Q25 — (B).** CE_IIW = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15. CE > 0,40–0,45 ⇒
exige pré-aquecimento e cuidados com hidrogênio difusível.

---

## 6. Soldagem e Ensaios Não Destrutivos

**Q26.** O pré-aquecimento na soldagem de aços de médio/alto carbono tem como
função principal:

- (A) aumentar a taxa de resfriamento e a dureza da ZTA
- (B) reduzir a velocidade de resfriamento, favorecer a difusão do hidrogênio e prevenir trinca a frio
- (C) aumentar a diluição do metal de base
- (D) substituir o tratamento térmico pós-soldagem em qualquer situação
- (E) eliminar a necessidade de END

**Q27.** Relacione corretamente processo e característica:

- (A) SMAW (eletrodo revestido) — exige gás de proteção externo
- (B) GTAW (TIG) — eletrodo consumível de tungstênio
- (C) GMAW (MIG/MAG) — eletrodo contínuo consumível com proteção gasosa
- (D) SAW (arco submerso) — indicado para soldagem em posição sobrecabeça
- (E) FCAW — não gera escória em nenhuma variante

**Q28.** Um ensaio capaz de detectar descontinuidades **volumétricas internas**,
como porosidade e inclusão de escória, com registro permanente em filme, é:

- (A) líquido penetrante
- (B) partículas magnéticas
- (C) radiografia (RX/gamagrafia)
- (D) estanqueidade com bolhas
- (E) inspeção visual

**Q29.** Sobre o ensaio por líquido penetrante (LP), é correto afirmar que:

- (A) detecta apenas descontinuidades **abertas à superfície** e pode ser aplicado a materiais não ferromagnéticos
- (B) detecta descontinuidades subsuperficiais em qualquer material
- (C) exige que a peça seja ferromagnética
- (D) substitui o ultrassom na avaliação de espessura remanescente
- (E) é o método indicado para medir a profundidade de trincas

**Q30.** A trinca a quente (solidificação) no cordão de solda está associada,
principalmente, a:

- (A) hidrogênio difusível e martensita na ZTA
- (B) segregação de elementos de baixo ponto de fusão (S e P) e formato desfavorável do cordão
- (C) resfriamento lento demais
- (D) uso de gás de proteção inerte
- (E) excesso de pré-aquecimento

### Gabarito comentado — Bloco 6

**Q26 — (B).** Trinca a frio (retardada) exige quatro fatores: hidrogênio +
microestrutura frágil (martensita) + tensão + temperatura baixa. O pré-aquecimento
ataca dois deles. O **TTPS** (alívio de tensões) é complementar, não substituto.

**Q27 — (C).** SMAW gera a própria proteção pela decomposição do revestimento (não
usa gás externo); no GTAW o tungstênio é **não consumível**; SAW é praticamente
restrito às posições plana/horizontal (fluxo granular por gravidade) e é o processo
de maior taxa de deposição para costuras longas; FCAW com fluxo rutílico gera escória.

**Q28 — (C).** Radiografia = volumétrico + registro permanente; é excelente para
porosidade/inclusões, porém **pouco sensível a trincas planares perpendiculares ao
feixe**. Para essas, o **ultrassom** (inclusive TOFD/phased array) é superior.

**Q29 — (A).** LP: superficial e aberto, aplicável a não porosos, ferrosos e não
ferrosos (muito usado em inox e alumínio). **Partículas magnéticas** detectam
superficial e **sub**superficial, mas só em materiais ferromagnéticos.

**Q30 — (B).** Trinca a quente ocorre ainda no estado pastoso, na linha de centro
do cordão; favorecida por S, P, alta diluição e cordões com relação
profundidade/largura elevada.

---

## 7. Vasos de Pressão, Caldeiras e NR-13

**Q31.** Pelo ASME VIII Divisão 1, a espessura mínima do costado cilíndrico
submetido a pressão interna (tensão circunferencial) é dada por
t = P·R/(S·E − 0,6·P). Para P = 1,5 MPa, R = 1.000 mm, S = 138 MPa e E = 1,0, a
espessura calculada (sem sobreespessura de corrosão) é aproximadamente:

- (A) 5,4 mm
- (B) 8,2 mm
- (C) 10,9 mm
- (D) 15,0 mm
- (E) 21,7 mm

**Q32.** Segundo a NR-13, a classificação dos vasos de pressão em categorias (I a V)
leva em conta:

- (A) apenas o volume do equipamento
- (B) a classe do fluido (potencial de risco) e o produto P·V
- (C) o material de fabricação e o ano de instalação
- (D) o tipo de tampo e a posição de instalação
- (E) a temperatura ambiente do local

**Q33.** O PMTA (Pressão Máxima de Trabalho Admissível) de um vaso de pressão:

- (A) é a pressão de projeto acrescida de 50 %
- (B) é a maior pressão compatível com o código de projeto, a espessura efetiva e a temperatura de operação, servindo de base para o ajuste dos dispositivos de segurança
- (C) equivale sempre à pressão do teste hidrostático
- (D) é definida livremente pelo operador da planta
- (E) só se aplica a caldeiras

**Q34.** O teste hidrostático em vasos de pressão é realizado com água, e não com ar
comprimido, principalmente porque:

- (A) a água é mais barata
- (B) o líquido é praticamente incompressível, armazenando pouca energia — uma ruptura não gera explosão
- (C) o ar não permite detectar vazamentos
- (D) a norma proíbe o uso de qualquer gás em qualquer circunstância
- (E) a água aumenta a resistência mecânica do material

**Q35.** Sobre os dispositivos de segurança de vasos e caldeiras:

- (A) o disco de ruptura é um dispositivo recloseável
- (B) a válvula de segurança tem abertura proporcional e é usada em líquidos
- (C) a válvula de segurança (safety valve) tem abertura rápida ("pop") e é usada para gases e vapores; a de alívio (relief valve) abre proporcionalmente e é típica de líquidos
- (D) os dispositivos devem ser ajustados acima da pressão de teste hidrostático
- (E) o vaso pode operar sem dispositivo de segurança se houver supervisão contínua

### Gabarito comentado — Bloco 7

**Q31 — (C).** t = 1,5 × 1.000 / (138 × 1,0 − 0,6 × 1,5) = 1.500/137,1 ≈ **10,9 mm**.
Some depois a sobreespessura de corrosão (c.a.) e arredonde para a chapa comercial.
*E é a eficiência de junta soldada: 1,0 com radiografia total, 0,85 parcial, 0,70 sem
radiografia (junta tipo 1).*

**Q32 — (B).** Fluidos classe A (inflamáveis, tóxicos, H₂, hidrocarbonetos leves...),
B, C (ar comprimido, N₂) e D (água/vapor). Cruzando o **grupo de potencial de risco**
(função de P·V) com a classe do fluido, chega-se à **categoria I a V**, que define
periodicidade de inspeção e qualificação do profissional habilitado.

**Q33 — (B).** PMTA é a referência para o set das válvulas de segurança. A pressão de
**teste hidrostático** é maior (tipicamente 1,3 × PMTA corrigida pela relação de
tensões admissíveis, no ASME VIII Div.1 atual).

**Q34 — (B).** Energia armazenada em gás comprimido é ordens de grandeza maior. Teste
pneumático só é admitido em situações justificadas e com procedimento de segurança
rigoroso.

**Q35 — (C).** Disco de ruptura é **não recloseável** (rompe e libera de forma
definitiva); pode ser usado isolado ou em série com válvula de segurança em serviços
corrosivos/com polimerização.

---

## 8. Tubulações, Válvulas e Corrosão

**Q36.** Na análise de flexibilidade de tubulações segundo a ASME B31.3, o objetivo
principal é:

- (A) garantir que a tubulação seja o mais rígida possível
- (B) limitar as tensões secundárias devidas à expansão térmica e as cargas transmitidas aos bocais dos equipamentos
- (C) dimensionar a espessura de parede à pressão interna
- (D) definir o material do isolamento térmico
- (E) selecionar o processo de soldagem

**Q37.** A válvula mais adequada para **regulagem/estrangulamento** de vazão em uma
linha de processo é a:

- (A) válvula gaveta
- (B) válvula globo
- (C) válvula de retenção tipo portinhola
- (D) válvula de esfera com passagem plena
- (E) válvula de segurança

**Q38.** A proteção catódica por **corrente impressa** difere da por anodos
galvânicos porque:

- (A) utiliza anodos de sacrifício de magnésio ou zinco
- (B) emprega uma fonte externa de corrente contínua (retificador) com anodos inertes, permitindo maior alcance e controle do potencial
- (C) não requer eletrólito
- (D) é aplicável apenas a estruturas aéreas
- (E) dispensa monitoramento de potencial

**Q39.** No critério usual de proteção catódica de estruturas de aço enterradas, o
potencial de proteção comumente adotado é de:

- (A) −850 mV em relação ao eletrodo de referência Cu/CuSO₄
- (B) +850 mV em relação ao eletrodo de calomelano
- (C) −250 mV em relação ao eletrodo de prata
- (D) 0 mV em relação ao hidrogênio
- (E) −1.500 mV em relação a Cu/CuSO₄, sem limite superior

**Q40.** A corrosão galvânica entre dois metais acoplados é **agravada** quando:

- (A) a área do ânodo é grande e a do cátodo é pequena
- (B) a área do ânodo é pequena e a do cátodo é grande
- (C) os metais estão próximos na série galvânica
- (D) não há eletrólito entre eles
- (E) há isolamento elétrico entre os componentes

### Gabarito comentado — Bloco 8

**Q36 — (B).** Tensões de expansão térmica são **secundárias** (autolimitadas,
governam fadiga por ciclos térmicos). Recursos típicos: liras, curvas, mudanças de
direção, juntas de expansão. Os limites de carga em bocais de bombas seguem a
**API 610** (e API 660/661 para trocadores).

**Q37 — (B).** Globo = regulagem (perda de carga alta). Gaveta e esfera = **bloqueio**
(aberto/fechado; regular com gaveta parcialmente aberta causa erosão e vibração).
Borboleta admite regulagem em serviços de baixa pressão/grandes diâmetros;
agulha para regulagem fina de pequenas vazões.

**Q38 — (B).** Galvânico (sacrifício): simples, sem energia externa, corrente
limitada, para estruturas pequenas ou bem revestidas. Corrente impressa: retificador
+ anodos inertes (grafite, Ti-MMO, Fe-Si), ideal para dutos longos.

**Q39 — (A).** Critério clássico dos **−850 mV** (ON) vs. Cu/CuSO₄, ou −950 mV em
solos anaeróbios com bactérias redutoras de sulfato. Potenciais excessivamente
negativos causam **superproteção**: desprendimento do revestimento e fragilização
por hidrogênio.

**Q40 — (B).** Relação **área desfavorável**: cátodo grande + ânodo pequeno concentra
a densidade de corrente anódica ⇒ perfuração rápida (ex.: parafuso de aço em chapa
de cobre). Solução: isolar eletricamente (juntas isolantes/flange kit), revestir o
cátodo, escolher metais próximos na série.

---

## 9. Máquinas de Fluxo

**Q41.** Segundo as leis de semelhança de bombas centrífugas, ao se aumentar a
rotação em 10 % (mesmo rotor e fluido), a potência absorvida aumenta
aproximadamente:

- (A) 10 %
- (B) 21 %
- (C) 33 %
- (D) 46 %
- (E) 100 %

**Q42.** Sobre a associação de bombas centrífugas:

- (A) em série, as vazões se somam para a mesma altura manométrica
- (B) em paralelo, as alturas manométricas se somam para a mesma vazão
- (C) em série, as alturas manométricas se somam para a mesma vazão; em paralelo, as vazões se somam para a mesma altura
- (D) a associação em paralelo é indicada para vencer grandes alturas
- (E) associações mistas são proibidas pela API 610

**Q43.** A cavitação em uma bomba centrífuga manifesta-se por:

- (A) aumento da altura manométrica e do rendimento
- (B) ruído de "cascalho", vibração, queda de vazão/pressão e erosão (pitting) na entrada do rotor
- (C) elevação da temperatura do mancal apenas
- (D) escoamento laminar no recalque
- (E) aumento do NPSH requerido pela redução da vazão

**Q44.** O fenômeno de **surge** (bombeamento) em compressores centrífugos:

- (A) ocorre em vazões **elevadas**, próximo ao stonewall
- (B) ocorre em vazões **reduzidas**, quando o compressor não sustenta a pressão de descarga, causando reversão cíclica do escoamento; é combatido pelo sistema anti-surge (reciclo)
- (C) é desejável para aumentar a eficiência
- (D) só ocorre em compressores alternativos
- (E) é resolvido fechando-se a válvula de sucção

**Q45.** Para serviço de **alta pressão diferencial e baixa vazão**, com gás,
o equipamento mais indicado é o compressor:

- (A) centrífugo de múltiplos estágios
- (B) axial
- (C) alternativo (de pistão)
- (D) tipo ventilador
- (E) ejetor a vapor de estágio único

### Gabarito comentado — Bloco 9

**Q41 — (C).** Leis de semelhança: Q ∝ N; H ∝ N²; P ∝ N³. (1,1)³ = 1,331 ⇒ **≈ 33 %**.
Muito cobrado também para variação do diâmetro do rotor (mesma lógica com D).

**Q42 — (C).** Série ⇒ soma de **alturas** (pressão); paralelo ⇒ soma de **vazões**.
Na prática, o ganho em paralelo é menor que o dobro porque o ponto de operação sobe
na curva do sistema.

**Q43 — (B).** Causa: NPSH_d < NPSH_r. Ações corretivas: elevar o nível de sucção,
reduzir perdas na sucção, baixar a temperatura do líquido, reduzir a rotação ou
usar indutor/rotor de dupla sucção.

**Q44 — (B).** Surge = limite **esquerdo** da curva (baixa vazão); **stonewall/choke**
= limite direito (Mach 1 na garganta). Proteção: linha de reciclo com válvula
anti-surge de ação rápida.

**Q45 — (C).** Alternativo: alta razão de compressão por estágio, vazão limitada,
boa para gases de peso molecular variável. Centrífugo: grandes vazões, pressões
moderadas por estágio. Axial: vazões muito grandes e baixa razão de compressão.

---

## 10. Elementos de Máquinas e Lubrificação

**Q46.** A vida nominal de um rolamento é dada por L₁₀ = (C/P)^p × 10⁶ rotações.
Para um rolamento **de esferas** com C = 50 kN e carga equivalente P = 5 kN, a vida
L₁₀ é:

- (A) 10 × 10⁶ rotações
- (B) 100 × 10⁶ rotações
- (C) 1.000 × 10⁶ rotações
- (D) 10.000 × 10⁶ rotações
- (E) 50 × 10⁶ rotações

**Q47.** Em um par de engrenagens cilíndricas de dentes retos engrenadas, é
condição necessária que:

- (A) tenham o mesmo número de dentes
- (B) tenham o mesmo módulo e o mesmo ângulo de pressão
- (C) tenham o mesmo diâmetro primitivo
- (D) girem no mesmo sentido
- (E) tenham larguras de face iguais

**Q48.** Na curva de Stribeck, o regime de lubrificação **hidrodinâmico** é
caracterizado por:

- (A) contato metal-metal intenso e coeficiente de atrito máximo
- (B) filme completo de óleo separando as superfícies, com atrito determinado pelo cisalhamento viscoso
- (C) pressões de contato extremamente altas e deformação elástica das superfícies
- (D) ausência total de lubrificante
- (E) uso obrigatório de aditivos EP

**Q49.** Comparando selo mecânico e engaxetamento (gaxeta) em bombas de processo:

- (A) a gaxeta não admite vazamento algum
- (B) o selo mecânico praticamente elimina o vazamento, sendo obrigatório em serviços com produtos inflamáveis ou tóxicos, conforme API 682
- (C) o selo mecânico exige aperto periódico da sobreposta
- (D) a gaxeta dispensa refrigeração/lubrificação
- (E) ambos apresentam o mesmo desempenho ambiental

**Q50.** No sistema ISO de tolerâncias e ajustes, o ajuste H7/g6 caracteriza um
ajuste:

- (A) com interferência
- (B) com folga
- (C) incerto
- (D) forçado prensado
- (E) de contração térmica

### Gabarito comentado — Bloco 10

**Q46 — (C).** p = 3 para esferas e 10/3 para rolos. (50/5)³ = 1.000 ⇒
**1.000 × 10⁶ rotações** (10⁹). Para converter em horas:
L₁₀h = L₁₀ / (60 × n[rpm]).

**Q47 — (B).** Módulo m = d/z e ângulo de pressão (usualmente 20°) iguais. A relação
de transmissão é i = z₂/z₁ = d₂/d₁ = n₁/n₂, e dentes retos externos giram em
sentidos **opostos**.

**Q48 — (B).** Sequência da curva de Stribeck: limítrofe (boundary) → misto →
hidrodinâmico. O mínimo de atrito fica na transição misto/hidrodinâmico. O regime
**elastohidrodinâmico (EHD)** é o dos contatos concentrados (rolamentos, engrenagens).

**Q49 — (B).** A gaxeta trabalha com **gotejamento controlado** (necessário para
lubrificar e resfriar) — inaceitável para produtos perigosos. A API 682 define
arranjos 1/2/3 e planos de selagem (flush plans 11, 21, 52, 53, 54 etc.).

**Q50 — (B).** Sistema furo-base (H = furo base, afastamento inferior zero). Letras
minúsculas de **a até h** ⇒ eixo menor que o furo ⇒ **folga**; de **p a z** ⇒
interferência; **j, k, m, n** ⇒ ajustes incertos.

---

## 11. Manutenção, Confiabilidade e Vibração

**Q51.** Um equipamento apresenta MTBF de 200 h e MTTR de 8 h. Sua disponibilidade
inerente é aproximadamente:

- (A) 92,0 %
- (B) 94,0 %
- (C) 96,2 %
- (D) 98,0 %
- (E) 99,6 %

**Q52.** Na curva da banheira, o período de **vida útil** é caracterizado por:

- (A) taxa de falhas decrescente, causada por defeitos de fabricação
- (B) taxa de falhas aproximadamente constante, com falhas aleatórias, modelada pela distribuição exponencial (β ≈ 1 em Weibull)
- (C) taxa de falhas crescente, por desgaste e fadiga
- (D) ausência total de falhas
- (E) falhas exclusivamente por erro de operação

**Q53.** A manutenção **preditiva** distingue-se da preventiva por:

- (A) ser executada em intervalos fixos de tempo ou uso
- (B) basear-se no monitoramento da condição do equipamento (vibração, termografia, análise de óleo, ultrassom), intervindo apenas quando há evidência de degradação
- (C) ocorrer somente após a falha funcional
- (D) dispensar planejamento e programação
- (E) aplicar-se apenas a equipamentos elétricos

**Q54.** Em análise de vibração de máquinas rotativas, um pico dominante na
frequência de **1× RPM** na direção radial indica tipicamente:

- (A) desalinhamento paralelo
- (B) desbalanceamento do rotor
- (C) defeito na pista externa do rolamento
- (D) cavitação
- (E) folga estrutural (looseness) de terceira ordem

**Q55.** A metodologia FMEA (Análise dos Modos de Falha e seus Efeitos) tem como
produto principal:

- (A) o cronograma de paradas de manutenção
- (B) a identificação sistemática dos modos de falha, seus efeitos e causas, com priorização pelo Número de Prioridade de Risco (NPR = severidade × ocorrência × detecção)
- (C) o cálculo da espessura mínima requerida de um vaso
- (D) o balanço térmico da unidade
- (E) o inventário de sobressalentes por criticidade de custo

### Gabarito comentado — Bloco 11

**Q51 — (C).** A = MTBF/(MTBF + MTTR) = 200/208 = **0,9615 ⇒ 96,2 %**.

**Q52 — (B).** Fase 1 (mortalidade infantil, β < 1) ⇒ combate-se com comissionamento
e burn-in; fase 2 (β = 1) ⇒ falhas aleatórias, preventiva por tempo **não** ajuda;
fase 3 (β > 1) ⇒ desgaste, aí sim a substituição programada faz sentido. Esse
raciocínio é a base da **RCM**.

**Q53 — (B).** Ordem de "maturidade": corretiva não planejada → corretiva planejada
→ preventiva (tempo) → preditiva (condição) → detectiva (teste de funções ocultas,
ex.: válvula de segurança) → engenharia de manutenção (eliminar a causa raiz).

**Q54 — (B).** 1× radial alto = desbalanceamento. **Desalinhamento** ⇒ 2× (e 1×)
com componente **axial** elevada. **Folga mecânica** ⇒ múltiplos harmônicos
(1×, 2×, 3×...) e sub-harmônicos 0,5×. **Rolamento** ⇒ frequências não síncronas e
altas (BPFO/BPFI), detectadas por envelope/demodulação. **Cavitação** ⇒ ruído
aleatório de banda larga em alta frequência.

**Q55 — (B).** FMEA prioriza ações pelo NPR. Complementa a RCM (que parte das funções
e falhas funcionais) e a análise de criticidade usada para definir a política de
manutenção de cada equipamento.

---

## Fórmulas para memorizar (folha de revisão rápida)

| Tema | Fórmula |
|---|---|
| Flambagem | P_cr = π²EI/L_e² |
| Torção em eixo maciço | τ = 16T/(πd³) |
| Flexão | σ = M·c/I |
| Vaso parede fina | σ_circ = pD/2t ; σ_long = pD/4t |
| ASME VIII Div.1 (costado) | t = PR/(SE − 0,6P) |
| von Mises (plano) | σ' = √(σ₁² − σ₁σ₂ + σ₂²) |
| Goodman | σ_a/S_e + σ_m/S_ut = 1/n |
| Reynolds | Re = ρVD/μ = VD/ν |
| Darcy-Weisbach | h_f = f(L/D)(V²/2g) |
| NPSH disponível | (p_atm − p_v)/γ ± h_geo − h_f |
| Potência hidráulica | P = ρgQH/η |
| Semelhança de bombas | Q∝N ; H∝N² ; P∝N³ |
| Carnot | η = 1 − T_f/T_q (K) |
| COP refrigeração | T_f/(T_q − T_f) |
| MLDT | (ΔT₁ − ΔT₂)/ln(ΔT₁/ΔT₂) |
| Trocador | q = U·A·F·MLDT |
| Condução | q = kAΔT/L |
| Vida de rolamento | L₁₀ = (C/P)^p ×10⁶ (p=3 esferas; 10/3 rolos) |
| Disponibilidade | A = MTBF/(MTBF + MTTR) |
| Confiabilidade (exponencial) | R(t) = e^(−λt) ; MTBF = 1/λ |
| Carbono equivalente (IIW) | CE = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15 |
| Joukowsky (golpe de aríete) | Δp = ρ·c·ΔV |

---

## Pegadinhas recorrentes da banca

1. **Temperatura em Kelvin** em qualquer rendimento/COP de Carnot.
2. **σ_circ é o dobro de σ_long** — a alternativa invertida é sempre uma das opções.
3. **Tresca é mais conservador** que von Mises (nunca o contrário).
4. **Gaveta bloqueia, globo regula.**
5. **Série soma altura, paralelo soma vazão** (em bombas).
6. **Surge = baixa vazão** (não alta).
7. **LP não detecta descontinuidade subsuperficial**; PM detecta, mas só em material
   ferromagnético.
8. **Radiografia é ruim para trinca** orientada perpendicularmente ao feixe.
9. **Contracorrente tem MLDT maior** que correntes paralelas.
10. **Na fase de falhas aleatórias, a manutenção preventiva por tempo não reduz a
    taxa de falhas.**
11. **Teste hidrostático > PMTA**, e o set da válvula de segurança se refere ao PMTA.
12. **Sensitização** ocorre entre ~425 e 815 °C (resfriamento lento nessa faixa ou
    ciclo térmico de soldagem).
