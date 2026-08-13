# Questões Discursivas e de Cálculo — Resolvidas Passo a Passo
## Petrobras / Transpetro — Engenheiro Mecânico

> Doze problemas no formato "prova discursiva / questão de cálculo", com resolução
> completa e comentário de projeto ao final de cada um. Resolva no papel antes de
> conferir — o objetivo aqui é treinar o **encadeamento**, não decorar resultado.

---

## P1 — Dimensionamento de vaso de pressão (ASME VIII Div. 1)

**Enunciado.** Um vaso cilíndrico vertical, com diâmetro interno de 1.500 mm e tampos
elípticos 2:1, opera com pressão de projeto de 1,2 MPa a 150 °C. O material é
SA-516 Gr. 70 (S = 138 MPa na temperatura de projeto), a junta longitudinal é do
Tipo 1 com radiografia por pontos (E = 0,85) e a sobreespessura de corrosão
especificada é de 3 mm. Determine:
(a) a espessura requerida do costado; (b) a espessura requerida do tampo;
(c) a PMTA do vaso considerando chapa comercial de 12,7 mm no estado corroído;
(d) a pressão do teste hidrostático.

### Resolução

**(a) Costado — tensão circunferencial**

t = P·R / (S·E − 0,6·P)

- P = 1,2 MPa; R = 750 mm; S·E = 138 × 0,85 = 117,3 MPa

t = (1,2 × 750) / (117,3 − 0,6 × 1,2) = 900 / 116,58 = **7,72 mm**

Somando a sobreespessura de corrosão: 7,72 + 3,0 = **10,72 mm** ⇒ adota-se chapa
comercial de **12,7 mm (½")**.

**(b) Tampo elíptico 2:1**

t = P·D / (2·S·E − 0,2·P) = (1,2 × 1.500) / (2 × 117,3 − 0,2 × 1,2)
t = 1.800 / 234,36 = **7,68 mm** ⇒ com corrosão, 10,68 mm ⇒ chapa de **12,7 mm**

**(c) PMTA no estado corroído**

Espessura disponível: t = 12,7 − 3,0 = 9,7 mm

P = S·E·t / (R + 0,6·t) = (117,3 × 9,7) / (750 + 0,6 × 9,7)
P = 1.137,8 / 755,82 = **1,51 MPa** (≈ 15,4 kgf/cm²)

**(d) Teste hidrostático**

P_teste = 1,3 × PMTA × (S_teste/S_projeto) ≈ 1,3 × 1,51 × 1,0 = **1,96 MPa**

### Comentário de projeto
A espessura do tampo elíptico 2:1 ficou praticamente igual à do costado — é justamente
por isso que ele é o tampo padrão na indústria: eficiência estrutural quase de
hemisférico com fabricação bem mais barata. Repare também que a PMTA (1,51 MPa) ficou
acima da pressão de projeto (1,2 MPa) por causa do arredondamento para a chapa
comercial; essa "folga" é real e pode ser usada para ajustar o set da válvula de
segurança, desde que documentada no prontuário.

---

## P2 — Seleção e verificação de bomba centrífuga

**Enunciado.** Uma bomba deve transferir 120 m³/h de água a 80 °C (ρ = 972 kg/m³;
p_v = 47,4 kPa) de um tanque atmosférico cujo nível está 2 m **acima** do eixo da
bomba. A perda de carga na sucção é 1,2 m e, no recalque, o desnível é de 25 m com
8 m de perda. O rendimento total da bomba é 72 % e o NPSH requerido no ponto de
operação é 5,0 m. Determine a AMT, o NPSH disponível, avalie o risco de cavitação e
calcule a potência de acionamento.

### Resolução

**(a) Altura manométrica total**

AMT = H_geométrica + Σh_f = 25 + (1,2 + 8,0) = **34,2 m**

**(b) NPSH disponível**

NPSH_d = (p_atm − p_v)/(ρ·g) + h_sucção − h_f,sucção

- (101.300 − 47.400) / (972 × 9,81) = 53.900 / 9.535 = 5,65 m
- NPSH_d = 5,65 + 2,0 − 1,2 = **6,45 m**

**(c) Verificação de cavitação**

Margem = NPSH_d − NPSH_r = 6,45 − 5,0 = **1,45 m** ⇒ superior ao mínimo usual de
0,5 a 1,0 m ⇒ **instalação adequada**, sem risco de cavitação no ponto nominal.

**(d) Potência de acionamento**

Q = 120/3.600 = 0,0333 m³/s

P_eixo = ρ·g·Q·H / η = (972 × 9,81 × 0,0333 × 34,2) / 0,72
P_eixo = 10.869 / 0,72 = 15.096 W ≈ **15,1 kW**

Com margem da API 610 (+10 % ou motor comercial imediatamente superior):
motor de **18,5 kW**.

### Comentário de projeto
O ponto sensível é a temperatura: a 80 °C a pressão de vapor consome 4,9 m dos
10,4 m de pressão atmosférica. Se o mesmo sistema operasse a 100 °C, p_v ≈ 101,3 kPa
e o termo barométrico zeraria — o NPSH_d cairia para 0,8 m e a bomba cavitaria. Por
isso bombas de fundo de torre trabalham sempre com coluna de líquido positiva
generosa (NPSH_d por gravidade).

---

## P3 — Trocador de calor casco e tubos

**Enunciado.** Um trocador resfria 8 kg/s de óleo (c_p = 2,1 kJ/kg·K) de 120 °C para
60 °C, usando água (c_p = 4,18 kJ/kg·K) que entra a 25 °C e sai a 45 °C, em
contracorrente. O coeficiente global de troca é U = 350 W/m²·K. Determine a carga
térmica, a vazão de água, a MLDT e a área de troca. Considere depois um arranjo
1-2 (um passe no casco, dois nos tubos) com fator de correção F = 0,90.

### Resolução

**(a) Carga térmica**

q = ṁ·c_p·ΔT = 8 × 2,1 × (120 − 60) = **1.008 kW**

**(b) Vazão de água**

ṁ_água = q / (c_p·ΔT) = 1.008 / (4,18 × 20) = **12,06 kg/s** (≈ 43,4 t/h)

**(c) MLDT (contracorrente)**

- ΔT₁ = 120 − 45 = 75 °C
- ΔT₂ = 60 − 25 = 35 °C

MLDT = (75 − 35) / ln(75/35) = 40 / 0,7621 = **52,5 °C**

**(d) Área — contracorrente pura**

A = q / (U · MLDT) = 1.008.000 / (350 × 52,5) = **54,9 m²**

**(e) Área — arranjo 1-2 com F = 0,90**

A = 1.008.000 / (350 × 0,90 × 52,5) = **61,0 m²** (+11 %)

### Comentário de projeto
O fator F pune o arranjo multipasse porque parte do escoamento é, na prática,
em corrente paralela. Regra da banca: **F < 0,80 indica arranjo inadequado** — a
solução é usar cascos em série ou aumentar o número de cascos. Vale notar também o
cruzamento de temperatura (saída da água a 45 °C, acima da saída do óleo a 60 °C? não,
aqui não há cruzamento) — quando existe cruzamento real, o arranjo 1-2 é inviável.

---

## P4 — Ciclo Rankine simples

**Enunciado.** Uma turbina recebe vapor a 4 MPa e 400 °C (h₁ = 3.214 kJ/kg;
s₁ = 6,769 kJ/kg·K) e descarrega em um condensador a 10 kPa
(h_f = 191,8 kJ/kg; h_fg = 2.392,8 kJ/kg; s_f = 0,6493; s_fg = 7,5009;
v_f = 0,00101 m³/kg). Considerando turbina e bomba isentrópicas, determine o título
na saída da turbina, os trabalhos específicos e o rendimento térmico do ciclo.

### Resolução

**(a) Título na exaustão (expansão isentrópica: s₂ = s₁)**

x₂ = (s₁ − s_f)/s_fg = (6,769 − 0,6493)/7,5009 = **0,816**

**(b) Entalpia na saída da turbina**

h₂ = h_f + x₂·h_fg = 191,8 + 0,816 × 2.392,8 = **2.144 kJ/kg**

**(c) Trabalhos específicos**

- Turbina: w_t = h₁ − h₂ = 3.214 − 2.144 = **1.070 kJ/kg**
- Bomba: w_b = v_f·(P₂ − P₁) = 0,00101 × (4.000 − 10) = **4,03 kJ/kg**
- h₄ = h₃ + w_b = 191,8 + 4,03 = 195,8 kJ/kg

**(d) Calor fornecido na caldeira**

q_in = h₁ − h₄ = 3.214 − 195,8 = **3.018 kJ/kg**

**(e) Rendimento térmico**

η = (w_t − w_b)/q_in = (1.070 − 4,03)/3.018 = **35,3 %**

### Comentário de projeto
Dois pontos que a banca adora: (i) o trabalho da bomba é **0,4 %** do trabalho da
turbina — daí a aproximação usual de desprezá-lo; (ii) o título de 0,816 significa
**18 % de umidade** na exaustão, muito acima do limite prático de ~12 %. Isso
justificaria **reaquecimento** ou elevação da temperatura de superaquecimento. Note
ainda que o rendimento de Carnot entre as mesmas temperaturas seria bem maior — a
diferença é o custo termodinâmico de a caldeira aquecer água líquida a baixa
temperatura.

---

## P5 — Eixo sob flexão e torção combinadas

**Enunciado.** Um eixo maciço de 60 mm de diâmetro, em aço com S_y = 350 MPa, está
submetido simultaneamente a um momento fletor de 1,5 kN·m e a um torque de 2,0 kN·m.
Determine as tensões atuantes e o coeficiente de segurança pelos critérios de
von Mises e de Tresca.

### Resolução

**(a) Tensão normal de flexão**

σ = 32·M/(π·d³) = (32 × 1.500 N·m) / (π × 0,06³)
σ = 48.000 / 6,786×10⁻⁴ = **70,7 MPa**

**(b) Tensão de cisalhamento por torção**

τ = 16·T/(π·d³) = 32.000 / 6,786×10⁻⁴ = **47,2 MPa**

**(c) Critério de von Mises (estado plano com σ e τ)**

σ' = √(σ² + 3τ²) = √(70,7² + 3 × 47,2²) = √(4.998 + 6.684) = **108,1 MPa**

n = S_y/σ' = 350/108,1 = **3,24**

**(d) Critério de Tresca**

σ'_Tresca = √(σ² + 4τ²) = √(4.998 + 8.911) = **117,9 MPa**

n = 350/117,9 = **2,97**

### Comentário de projeto
Tresca resultou em coeficiente de segurança **menor** (2,97 contra 3,24), confirmando
seu caráter mais conservador — a diferença máxima entre os dois critérios é de 15,5 %,
e ocorre exatamente em cisalhamento puro. Em um projeto real, esse eixo ainda
precisaria ser verificado à **fadiga** (com fator de concentração de tensões nos
rasgos de chaveta e mudanças de seção), o que normalmente é mais restritivo que a
verificação estática.

---

## P6 — Coluna: Euler ou Johnson?

**Enunciado.** Um perfil tubular de aço (D_ext = 114,3 mm, espessura 6,02 mm),
com 4 m de comprimento, engastado em uma extremidade e rotulado na outra
(L_e = 0,7·L), tem E = 200 GPa e S_y = 250 MPa. Determine a carga crítica de
flambagem.

### Resolução

**(a) Propriedades geométricas**

- d_int = 114,3 − 2 × 6,02 = 102,26 mm
- A = (π/4)(114,3² − 102,26²) = (π/4)(2.607) = **2.048 mm²**
- I = (π/64)(114,3⁴ − 102,26⁴) = (π/64)(6,133×10⁷) = **3,010×10⁶ mm⁴**
- Raio de giração: r = √(I/A) = √(3,010×10⁶/2.048) = **38,3 mm**

**(b) Índice de esbeltez**

L_e = 0,7 × 4.000 = 2.800 mm ⇒ λ = L_e/r = 2.800/38,3 = **73,0**

**(c) Esbeltez de transição**

λ_c = √(2π²E/S_y) = √(2 × 9,8696 × 200.000/250) = √15.791 = **125,7**

Como **λ (73,0) < λ_c (125,7)**, a coluna é **intermediária** — a fórmula de Euler
**não se aplica** e deve-se usar a parábola de Johnson.

**(d) Johnson**

σ_cr = S_y·[1 − S_y·λ²/(4π²E)] = 250 × [1 − (250 × 5.329)/(4 × 9,8696 × 200.000)]
σ_cr = 250 × [1 − 0,1687] = **207,8 MPa**

P_cr = σ_cr · A = 207,8 × 2.048 = **425,5 kN**

**(e) Comparação com Euler (uso indevido)**

P_Euler = π²EI/L_e² = (9,8696 × 200.000 × 3,010×10⁶)/2.800² = **758 kN**

### Comentário de projeto
Aplicar Euler fora de sua faixa superestimaria a capacidade em **78 %** — erro grave e
a favor da insegurança. A regra é sempre calcular λ primeiro e compará-lo com λ_c:
λ > λ_c ⇒ Euler (flambagem elástica); λ < λ_c ⇒ Johnson (flambagem inelástica);
λ muito baixo ⇒ compressão simples, governada por escoamento.

---

## P7 — Perda de carga em linha de recalque

**Enunciado.** Uma linha de aço-carbono de 6" Sch 40 (D_int = 154,05 mm;
ε = 0,046 mm) com 500 m de comprimento transporta 150 m³/h de água a 20 °C
(ν = 1,004×10⁻⁶ m²/s). Determine a velocidade, o regime de escoamento, o fator de
atrito e a perda de carga distribuída.

### Resolução

**(a) Velocidade**

- Q = 150/3.600 = 0,04167 m³/s
- A = (π/4) × 0,15405² = 0,018637 m²
- V = Q/A = **2,24 m/s** (dentro da faixa econômica usual de 1 a 3 m/s)

**(b) Número de Reynolds**

Re = V·D/ν = (2,24 × 0,15405)/1,004×10⁻⁶ = **3,43×10⁵** ⇒ **turbulento**

**(c) Rugosidade relativa e fator de atrito (Swamee-Jain)**

- ε/D = 0,046/154,05 = 2,99×10⁻⁴
- f = 0,25/[log₁₀(ε/3,7D + 5,74/Re^0,9)]² = 0,25/[log₁₀(1,41×10⁻⁴)]²
- f = 0,25/14,84 = **0,0169**

**(d) Perda de carga distribuída (Darcy-Weisbach)**

h_f = f·(L/D)·(V²/2g) = 0,0169 × (500/0,15405) × (2,24²/19,62)
h_f = 0,0169 × 3.246 × 0,255 = **≈ 14,0 m**

### Comentário de projeto
Duas verificações que a banca cobra em sequência: a **velocidade econômica** (acima
de ~3 m/s começa erosão e ruído; abaixo de ~1 m/s há deposição de sólidos) e o efeito
quadrático da vazão. Se a vazão fosse 200 m³/h, h_f subiria para ~24 m — quase o
dobro, com apenas 33 % a mais de vazão. Faltaria ainda somar as **perdas localizadas**
(curvas, válvulas, entradas), normalmente estimadas pelo método dos comprimentos
equivalentes e que em linhas curtas podem superar a perda distribuída.

---

## P8 — Isolamento térmico de linha de vapor

**Enunciado.** Uma linha de vapor de 6" (D_ext = 168,3 mm), com temperatura de parede
de 180 °C, será isolada com lã de rocha (k = 0,045 W/m·K) de 50 mm de espessura. O
coeficiente de convecção externo é h = 10 W/m²·K e o ar ambiente está a 30 °C.
Calcule a perda de calor por metro de tubo, a temperatura da superfície externa do
isolamento e compare com a linha nua.

### Resolução

**(a) Resistências térmicas por metro (r₁ = 0,0842 m; r₂ = 0,1342 m)**

- Condução no isolamento: R_cond = ln(r₂/r₁)/(2πk) = ln(1,594)/(2π × 0,045)
  = 0,4664/0,2827 = **1,650 m·K/W**
- Convecção externa: R_conv = 1/(h·2π·r₂) = 1/(10 × 0,8432) = **0,119 m·K/W**
- R_total = **1,769 m·K/W**

**(b) Perda de calor por metro**

q' = ΔT/R_total = (180 − 30)/1,769 = **84,8 W/m**

**(c) Temperatura da superfície externa**

T_sup = T_amb + q'·R_conv = 30 + 84,8 × 0,119 = **40,1 °C**

Abaixo do limite de 60 °C usualmente adotado para proteção pessoal ⇒ **aprovado**.

**(d) Linha nua (sem isolamento)**

q' = h·(2π·r₁)·ΔT = 10 × (2π × 0,0842) × 150 = **793 W/m**

Redução obtida com o isolamento: (793 − 84,8)/793 = **89 %**

### Comentário de projeto
A resistência dominante é a do isolamento (93 % do total) — por isso a espessura
econômica é definida pelo balanço entre custo do material e valor da energia
economizada, não pelo coeficiente de convecção. Atenção ao conceito de **raio crítico
de isolamento** (r_cr = k/h = 0,045/10 = 4,5 mm): como r₁ = 84,2 mm ≫ r_cr, qualquer
acréscimo de isolamento reduz a perda. Em cabos e tubos muito finos isso pode se
inverter.

---

## P9 — Vida remanescente e intervalo de inspeção (API 510)

**Enunciado.** Um vaso de pressão foi fabricado com chapa de 12,7 mm e tem espessura
mínima requerida de 8,0 mm. As medições de espessura por ultrassom no ponto mais
crítico foram: 2016 → 12,0 mm; 2020 → 11,0 mm; 2024 → 10,2 mm. Determine as taxas de
corrosão de curto e de longo prazo, a vida remanescente e o intervalo máximo até a
próxima inspeção interna.

### Resolução

**(a) Taxa de corrosão de longo prazo (primeira × última medição)**

TC_LP = (12,0 − 10,2)/(2024 − 2016) = 1,8/8 = **0,225 mm/ano**

**(b) Taxa de corrosão de curto prazo (duas últimas medições)**

TC_CP = (11,0 − 10,2)/(2024 − 2020) = 0,8/4 = **0,200 mm/ano**

**(c) Taxa adotada**

Adota-se a **maior** entre as duas (critério conservador da API 510):
TC = **0,225 mm/ano**

**(d) Vida remanescente**

VR = (t_atual − t_mínima)/TC = (10,2 − 8,0)/0,225 = **9,8 anos**

**(e) Intervalo até a próxima inspeção interna**

Intervalo = menor valor entre **metade da vida remanescente** e **10 anos**:
9,8/2 = **4,9 anos** ⇒ próxima inspeção interna em **2028** (aproximadamente
4 anos e 11 meses).

### Comentário de projeto
Se a taxa de curto prazo fosse **maior** que a de longo prazo, isso indicaria
**aceleração do processo corrosivo** — sinal de mudança de condição operacional
(troca de carga, contaminante novo, falha de inibidor) e motivo para investigação,
não apenas para recalcular prazo. Repare também que os 3 mm de sobreespessura de
corrosão previstos no projeto (12,7 − 8,0 = 4,7 mm de margem total) já foram
consumidos em mais da metade.

---

## P10 — Confiabilidade e disponibilidade de sistema

**Enunciado.** Uma estação de bombeamento tem três bombas idênticas, cada uma com
confiabilidade R = 0,90 para uma missão de 1 ano, MTBF de 4.000 h e MTTR de 24 h.
Calcule: (a) a confiabilidade do conjunto se as três forem necessárias (série);
(b) se apenas uma for necessária (paralelo pleno, 1 de 3); (c) se duas forem
necessárias (2 de 3); (d) a disponibilidade inerente de uma bomba; (e) a
confiabilidade de uma bomba para 2.000 h de operação, supondo taxa de falha constante.

### Resolução

**(a) Sistema em série (todas necessárias)**

R_série = R³ = 0,90³ = **0,729** (72,9 %)

**(b) Paralelo pleno — 1 de 3**

R_paralelo = 1 − (1 − R)³ = 1 − 0,10³ = 1 − 0,001 = **0,999** (99,9 %)

**(c) Redundância parcial — 2 de 3**

R = 3·R²·(1 − R) + R³ = 3 × 0,81 × 0,10 + 0,729 = 0,243 + 0,729 = **0,972** (97,2 %)

**(d) Disponibilidade inerente**

A = MTBF/(MTBF + MTTR) = 4.000/(4.000 + 24) = **0,9940** (99,40 %)

**(e) Confiabilidade para 2.000 h (distribuição exponencial)**

- λ = 1/MTBF = 1/4.000 = 2,5×10⁻⁴ falhas/h
- R(t) = e^(−λt) = e^(−2,5×10⁻⁴ × 2.000) = e^(−0,5) = **0,6065** (60,7 %)

### Comentário de projeto
A comparação entre (a), (b) e (c) é o argumento quantitativo da **redundância**:
sair de série para 1-de-3 elevou a confiabilidade de 72,9 % para 99,9 %. Na prática,
o ganho real é menor porque existem **falhas de causa comum** (mesma linha de sucção,
mesmo painel elétrico, mesmo erro de manutenção) que atingem as três bombas
simultaneamente — é isso que o fator beta do modelo de causa comum captura. Note ainda
que R(MTBF) = e⁻¹ = 36,8 %: um equipamento tem apenas 37 % de chance de sobreviver
até o seu próprio MTBF, resultado contraintuitivo bastante cobrado.

---

## P11 — Compressor alternativo: eficiência volumétrica e estágios

**Enunciado.** Um compressor alternativo aspira ar a 1 bar e 300 K e descarrega a
7 bar. O expoente politrópico é n = 1,35, o espaço morto vale 6 % e o volume
deslocado é de 0,05 m³ por ciclo, a 300 rpm (R_ar = 0,287 kJ/kg·K). Determine:
(a) a eficiência volumétrica; (b) a vazão aspirada; (c) a temperatura de descarga;
(d) o trabalho específico; (e) o ganho ao dividir em dois estágios com resfriamento
intermediário.

### Resolução

**(a) Eficiência volumétrica**

η_v = 1 − c·[(P₂/P₁)^(1/n) − 1] = 1 − 0,06 × [7^0,741 − 1]
7^0,741 = 4,23 ⇒ η_v = 1 − 0,06 × 3,23 = **0,806 (80,6 %)**

**(b) Vazão aspirada**

Q = V_deslocado × η_v × N = 0,05 × 0,806 × 300 = **12,1 m³/min**

**(c) Temperatura de descarga**

T₂ = T₁·(P₂/P₁)^((n−1)/n) = 300 × 7^0,259 = 300 × 1,656 = **497 K ≈ 224 °C**

**(d) Trabalho específico politrópico**

w = [n/(n−1)]·R·T₁·[(P₂/P₁)^((n−1)/n) − 1]
w = 3,857 × 0,287 × 300 × (1,656 − 1) = 3,857 × 86,1 × 0,656 = **218 kJ/kg**

**(e) Dois estágios com intercooler**

Pressão intermediária ótima: P_i = √(P₁·P₂) = √(1 × 7) = **2,65 bar**
(razão de compressão igual em cada estágio: 2,65)

- T saída de cada estágio: 300 × 2,65^0,259 = 300 × 1,287 = **386 K ≈ 113 °C**
- w_total = 2 × 3,857 × 86,1 × (1,287 − 1) = **191 kJ/kg**

Economia de trabalho: (218 − 191)/218 = **12,4 %**

### Comentário de projeto
Além da economia de 12,4 % de energia, o ganho decisivo é a **temperatura de
descarga**: cair de 224 °C para 113 °C mantém o óleo lubrificante dentro da faixa
segura (o limite prático típico é 135–150 °C, acima do qual há risco de carbonização
das válvulas e até de incêndio no cilindro). Esse é o motivo real de se estagiar a
compressão, mais até que o rendimento.

---

## P12 — Soldabilidade: carbono equivalente e procedimento

**Enunciado.** Um tubo de aço-carbono ligado deve ser soldado em campo. A análise
química informa: C = 0,22 %; Mn = 1,20 %; Cr = 0,15 %; Mo = 0,05 %; V = 0 %;
Ni = 0,10 %; Cu = 0,20 %. A espessura é de 25 mm e o serviço é com H₂S úmido.
Avalie a soldabilidade e proponha os cuidados de procedimento.

### Resolução

**(a) Carbono equivalente (fórmula do IIW)**

CE = C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15

CE = 0,22 + 1,20/6 + (0,15 + 0,05 + 0)/5 + (0,10 + 0,20)/15
CE = 0,22 + 0,200 + 0,040 + 0,020 = **0,48**

**(b) Avaliação**

| Faixa de CE | Soldabilidade |
|---|---|
| < 0,40 | Boa — geralmente sem pré-aquecimento |
| 0,40 a 0,50 | Moderada — pré-aquecimento recomendado |
| > 0,50 | Difícil — pré-aquecimento e controles rigorosos obrigatórios |

Com **CE = 0,48** e espessura de 25 mm, o aço se enquadra na faixa de soldabilidade
**moderada, exigindo pré-aquecimento**.

**(c) Cuidados de procedimento propostos**

1. **Pré-aquecimento** de 100 a 150 °C, verificado com termômetro de contato ou giz
   térmico, estendendo-se por no mínimo 75 mm de cada lado do bisel.
2. **Consumível de baixo hidrogênio** (E7018 ou E8018 ressecado conforme o fabricante,
   mantido em estufa portátil a 70–100 °C) para limitar o hidrogênio difusível.
3. **Controle de temperatura de interpasse** (máximo ~250 °C) para não prejudicar a
   tenacidade da ZTA.
4. **Tratamento térmico pós-soldagem (PWHT)** — obrigatório neste caso, não pela
   espessura (25 mm < 38 mm), mas pelo **serviço com H₂S úmido**, que exige limitar a
   dureza da ZTA a **248 HV (22 HRC)**, conforme NACE MR0175/ISO 15156.
5. **Ensaios não destrutivos**: radiografia ou ultrassom da junta e, considerando a
   susceptibilidade a trinca a frio (retardada), a inspeção final deve ser feita
   **48 h após** a soldagem.
6. **Qualificação de EPS/RQPS** conforme ASME IX, incluindo ensaio de dureza.

### Comentário de projeto
O ponto que separa a resposta boa da resposta completa é perceber que o **serviço**
(H₂S úmido) impõe requisito mais severo que a **espessura**. Trinca a frio precisa dos
quatro fatores simultâneos — hidrogênio, microestrutura frágil, tensão e temperatura
baixa —, e o procedimento acima ataca cada um deles: consumível ressecado
(hidrogênio), pré-aquecimento (microestrutura), PWHT (tensões residuais) e controle de
interpasse (velocidade de resfriamento).
