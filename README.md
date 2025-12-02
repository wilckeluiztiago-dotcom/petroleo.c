# PrevisorPetroleo - Sistema de Previsão de Preços de Petróleo

**Autor:** Luiz Tiago Wilcke  
**Data:** 2025

Sistema avançado de análise e previsão de preços do barril de petróleo utilizando a biblioteca estatística de alta performance **StatisLT** (C) integrada com Python.

---

## 🎯 Características

### Biblioteca StatisLT (C)
- ✅ **Estatísticas Descritivas**: média, mediana, desvio padrão, assimetria, curtose
- ✅ **Modelos de Regressão**: linear e polinomial com R²
- ✅ **Séries Temporais**: médias móveis, suavização exponencial
- ✅ **Modelo ARIMA**: previsão autorregressiva integrada
- ✅ **Análise de Correlação**: ACF, PACF, matriz de correlação
- ✅ **Testes Estatísticos**: ADF, t-test, qui-quadrado
- ✅ **Previsão**: intervalos de confiança, métricas de erro (RMSE, MAE, MAPE)
- ⚡ **Alta Performance**: compilada com -O3, otimizada para velocidade

### Programa Python
- 📊 **Coleta de Dados**: Yahoo Finance (Brent, WTI) com cache local
- 🔄 **Processamento**: indicadores técnicos (RSI, Bollinger, MM, EMA)
- 🤖 **Modelos**: integração transparente com StatisLT via ctypes
- 📈 **Visualização**: gráficos profissionais, dashboards interativos
- 🎨 **Interface**: menu interativo no terminal

---

## 📦 Instalação

### Requisitos
- **Sistema Operacional**: Linux (testado em Ubuntu/Debian)
- **Compilador**: GCC com suporte a C11
- **Python**: 3.8 ou superior

### Dependências Python
```bash
pip install numpy pandas matplotlib seaborn yfinance scipy
```

### Compilar Biblioteca StatisLT
```bash
cd /home/luiztiagowilcke188/Área\ de\ trabalho/Projetos/PrevisorPetroleo
make clean && make
```

---

## 🚀 Uso

### Executar Programa Principal
```bash
python3 app/main.py
```

### Menu Interativo
```
1. 📊 Analisar Dados Históricos
2. 🔮 Fazer Previsão de Preços
3. 📈 Gerar Gráficos e Dashboard
4. 📉 Análise Estatística Completa
5. 🧪 Testar Biblioteca StatisLT
```

---

## 📁 Estrutura do Projeto

```
PrevisorPetroleo/
├── StatisLT.h            # Header da biblioteca C
├── StatisLT.c            # Implementação C (2000+ linhas)
├── Makefile              # Compilação otimizada
├── libStatisLT.so        # Biblioteca compartilhada
├── config.py             # Configurações e bindings ctypes
├── dados/
│   ├── coletor.py       # Coleta de dados Yahoo Finance
│   ├── processador.py   # Indicadores técnicos
│   └── cache/           # Cache de dados históricos
├── modelos/
│   └── estatistico.py   # Interface Python-StatisLT
├── visualizacao/
│   └── graficos.py      # Geração de gráficos
├── app/
│   └── main.py          # Programa principal
├── resultados/          # Gráficos e relatórios exportados
└── README.md
```

---

## 🔬 Biblioteca StatisLT - API

### Estatísticas Descritivas
```c
SLT_EstatisticasDescritivas SLT_CalcularEstatisticas(const double* dados, int tamanho);
```

### Regressão
```c
double SLT_RegressaoLinear(const double* x, const double* y, int tamanho, 
                           double* a, double* b);
```

### Previsão
```c
SLT_Previsao SLT_PreverTendenciaLinear(const double* dados, int tamanho, 
                                        int horizonte, double confianca);
```

---

**Desenvolvido com ❤️ por Luiz Tiago Wilcke - 2025**
