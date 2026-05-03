# 🎮 Connect 4 em Python

Implementação do jogo **Connect 4 (Lig 4)** desenvolvida em Python, com foco no uso de **matrizes**, lógica de programação e manipulação de arquivos.

---

## 📌 Sobre

O jogo simula o clássico Connect 4, onde dois jogadores alternam turnos escolhendo uma coluna de um tabuleiro **6x7**.  
A peça inserida “cai” até a posição mais baixa disponível, respeitando a gravidade.

O objetivo é formar uma sequência de **4 peças iguais** na horizontal, vertical ou diagonal.

---

## ⚙️ Funcionalidades

- Tabuleiro representado por matriz 6x7
- Sistema de turnos entre dois jogadores
- Simulação de gravidade nas jogadas
- Verificação de vitória:
  - Horizontal
  - Vertical
  - Diagonal
- Detecção de empate
- Sistema de pontuação:
  - Vitória: **10 pontos**
  - Derrota: **0 pontos**
  - Empate: **3 pontos**
- Registro de partidas em arquivo `.txt`
- Exibição de ranking ordenado por desempenho

---

## 🧠 Conceitos aplicados

- Estruturas de repetição (`for`, `while`)
- Estruturas condicionais (`if`)
- Matrizes (listas bidimensionais)
- Funções
- Manipulação de arquivos
- Tratamento de exceções (`try/except`)

---

## ▶️ Como executar

1. Certifique-se de ter o Python instalado  
2. Execute o arquivo:

```bash
python nome_do_arquivo.py
