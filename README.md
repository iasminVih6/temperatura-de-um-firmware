# Temperatura de um Firmware

Este projeto simula um sistema de **monitoramento de temperatura** em um firmware usando **Python**.  
Ele gera leituras de temperatura aleatórias, emite **alertas inteligentes** quando os valores saem da faixa normal e exibe um **gráfico em tempo real** com as variações detectadas.

---

## Funcionalidades
- Simulação de leituras de sensor de temperatura (entre 20 °C e 50 °C);  
- Mensagens automáticas de **alerta**, **aquecimento** ou **status normal**;  
- Exibição de **gráfico dinâmico** atualizado a cada segundo;  
- Linhas de referência no gráfico indicando limites de temperatura (25 °C e 40 °C).

---

## Como funciona

1. A função `ler_sensor()` gera valores aleatórios entre 20 e 50.  
2. A função `firmware()` interpreta a leitura e retorna mensagens como:
   - 🔴 **[ALERTA!]** Temperatura acima de 40 °C → Ativar resfriamento  
   - 🟠 **[INFORMAÇÃO]** Temperatura abaixo de 25 °C → Ativar aquecimento  
   - 🟢 **[OK]** Dentro do intervalo normal  
3. O gráfico é atualizado em tempo real usando o **Matplotlib**.  
4. A simulação executa 20 leituras (uma por segundo).

---

## 🧩 Tecnologias utilizadas
- Python 3  
- Matplotlib*
- Random(para simulação de dados)  
- Time(para o intervalo entre leituras)
---
## ⚙️ Como executar

1. Clone este repositório no cmd:
   ```bash
   git clone https://github.com/iasminVih6/temperatura-de-um-firmware.git
   -----
   Entre na pasta do projeto:
   cd temperatura-de-um-firmware
   -----
   Entre na subpasta com o código:
   cd temperatura_real
   -----
   instale as dependências:
   pip install matplotlib
   -----
   Execute o programa:
   python temperatura.py
   =======================
Exemplo de saida:
[OK] 30°C! Dentro do normal
[ALERTA!] 45°C! Ativar resfriamento
[INFORMAÇÃO] 22°C! Ativar aquecimento
=======================================
No gráfico:
Linha vermelha → limite superior (40 °C)
Linha laranja → limite inferior (25 °C)
Linha azul → temperaturas registradas ao longo do tempo



