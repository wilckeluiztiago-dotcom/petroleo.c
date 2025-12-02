"""
Módulo de Visualização
Autor: Luiz Tiago Wilcke

Gera gráficos para análise e previsão de preços
"""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# Configurar estilo
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

class GeradorGraficos:
    """Gera visualizações de dados e previsões"""
    
    def __init__(self, estilo='dark'):
        self.estilo = estilo
        if estilo == 'dark':
            plt.style.use('dark_background')
        
        self.cores = {
            'preco': '#2E86AB',
            'previsao': '#A23B72',
            'intervalo': '#F18F01',
            'tendencia': '#C73E1D',
            'mm': '#6A994E'
        }
    
    def grafico_serie_temporal(self, datas, precos, titulo="Preço do Petróleo",
                              salvar_como=None):
        """Gráfico básico de série temporal"""
        fig, ax = plt.subplots(figsize=(14, 7))
        
        ax.plot(datas, precos, color=self.cores['preco'], linewidth=2, label='Preço')
        ax.set_title(titulo, fontsize=18, fontweight='bold')
        ax.set_xlabel('Data', fontsize=14)
        ax.set_ylabel('Preço (USD/barril)', fontsize=14)
        ax.legend(fontsize=12)
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if salvar_como:
            plt.savefig(salvar_como, dpi=300, bbox_inches='tight')
            print(f"✓ Gráfico salvo: {salvar_como}")
        else:
            plt.show()
        
        plt.close()
    
    def grafico_previsao(self, datas_historicas, precos_historicos,
                        datas_previsao, precos_previstos,
                        intervalo_inf=None, intervalo_sup=None,
                        titulo="Previsão de Preço", salvar_como=None):
        """Gráfico com histórico e previsão"""
        fig, ax = plt.subplots(figsize=(16, 8))
        
        # Histórico
        ax.plot(datas_historicas, precos_historicos, 
               color=self.cores['preco'], linewidth=2, label='Histórico', alpha=0.8)
        
        # Previsão
        ax.plot(datas_previsao, precos_previstos,
               color=self.cores['previsao'], linewidth=2.5, 
               label='Previsão', linestyle='--', marker='o', markersize=4)
        
        # Intervalo de confiança
        if intervalo_inf is not None and intervalo_sup is not None:
            ax.fill_between(datas_previsao, intervalo_inf, intervalo_sup,
                           color=self.cores['intervalo'], alpha=0.2,
                           label='Intervalo de Confiança 95%')
        
        ax.set_title(titulo, fontsize=20, fontweight='bold', pad=20)
        ax.set_xlabel('Data', fontsize=14)
        ax.set_ylabel('Preço (USD/barril)', fontsize=14)
        ax.legend(fontsize=12, loc='best')
        ax.grid(True, alpha=0.3)
        
        # Linha vertical separando histórico de previsão
        ax.axvline(x=datas_historicas[-1], color='white', 
                  linestyle=':', alpha=0.5, linewidth=1.5)
        
        plt.tight_layout()
        
        if salvar_como:
            plt.savefig(salvar_como, dpi=300, bbox_inches='tight')
            print(f"✓ Gráfico de previsão salvo: {salvar_como}")
        else:
            plt.show()
        
        plt.close()
    
    def grafico_multiplas_series(self, df, colunas, titulo="Comparação de Séries",
                                salvar_como=None):
        """Gráfico com múltiplas séries temporais"""
        fig, ax = plt.subplots(figsize=(14, 7))
        
        for i, coluna in enumerate(colunas):
            ax.plot(df.index, df[coluna], linewidth=2, label=coluna, alpha=0.8)
        
        ax.set_title(titulo, fontsize=18, fontweight='bold')
        ax.set_xlabel('Data', fontsize=14)
        ax.set_ylabel('Valor', fontsize=14)
        ax.legend(fontsize=11, loc='best')
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if salvar_como:
            plt.savefig(salvar_como, dpi=300, bbox_inches='tight')
            print(f"✓ Gráfico salvo: {salvar_como}")
        else:
            plt.show()
        
        plt.close()
    
    def grafico_estatisticas(self, stats_dict, titulo="Estatísticas Descritivas",
                            salvar_como=None):
        """Visualização de estatísticas descritivas"""
        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        
        # Gráfico de barras
        nomes = list(stats_dict.keys())[:8]  # Primeiras 8 estatísticas
        valores = [stats_dict[k] for k in nomes]
        
        axes[0].barh(nomes, valores, color=self.cores['preco'], alpha=0.7)
        axes[0].set_title('Estatísticas Principais', fontsize=14, fontweight='bold')
        axes[0].set_xlabel('Valor', fontsize=12)
        axes[0].grid(axis='x', alpha=0.3)
        
        # Box plot conceitual (se tivermos dados)
        info_text = f"""
Resumo Estatístico:

Média: {stats_dict.get('media', 0):.2f}
Mediana: {stats_dict.get('mediana', 0):.2f}
Desvio Padrão: {stats_dict.get('desvio_padrao', 0):.2f}
Variância: {stats_dict.get('variancia', 0):.2f}

Mín: {stats_dict.get('minimo', 0):.2f}
Q1: {stats_dict.get('quartil_1', 0):.2f}
Q3: {stats_dict.get('quartil_3', 0):.2f}
Máx: {stats_dict.get('maximo', 0):.2f}

Assimetria: {stats_dict.get('assimetria', 0):.3f}
Curtose: {stats_dict.get('curtose', 0):.3f}
        """
        
        axes[1].text(0.1, 0.5, info_text, fontsize=11, family='monospace',
                    verticalalignment='center')
        axes[1].axis('off')
        
        fig.suptitle(titulo, fontsize=16, fontweight='bold', y=0.98)
        plt.tight_layout()
        
        if salvar_como:
            plt.savefig(salvar_como, dpi=300, bbox_inches='tight')
            print(f"✓ Gráfico de estatísticas salvo: {salvar_como}")
        else:
            plt.show()
        
        plt.close()
    
    def grafico_correlacao(self, df, colunas, titulo="Matriz de Correlação",
                          salvar_como=None):
        """Heatmap de correlação"""
        fig, ax = plt.subplots(figsize=(10, 8))
        
        correlacao = df[colunas].corr()
        
        sns.heatmap(correlacao, annot=True, fmt='.2f', cmap='coolwarm',
                   center=0, square=True, linewidths=1, ax=ax,
                   cbar_kws={"shrink": 0.8})
        
        ax.set_title(titulo, fontsize=16, fontweight='bold', pad=20)
        
        plt.tight_layout()
        
        if salvar_como:
            plt.savefig(salvar_como, dpi=300, bbox_inches='tight')
            print(f"✓ Heatmap salvo: {salvar_como}")
        else:
            plt.show()
        
        plt.close()
    
    def dashboard_completo(self, df, previsao_dict, salvar_como=None):
        """Dashboard com múltiplos gráficos"""
        fig = plt.figure(figsize=(18, 12))
        gs = fig.add_gridspec(3, 2, hspace=0.3, wspace=0.3)
        
        # 1. Série temporal principal
        ax1 = fig.add_subplot(gs[0, :])
        ax1.plot(df.index, df['Fechamento'], color=self.cores['preco'], 
                linewidth=2, label='Preço Histórico')
        if 'MM_20' in df.columns:
            ax1.plot(df.index, df['MM_20'], color=self.cores['mm'], 
                    linewidth=1.5, alpha=0.7, label='MM 20')
        ax1.set_title('Série Temporal de Preços', fontsize=14, fontweight='bold')
        ax1.set_ylabel('Preço (USD)', fontsize=11)
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # 2. Previsão
        ax2 = fig.add_subplot(gs[1, 0])
        ultimos_30 = df.tail(30)
        ax2.plot(ultimos_30.index, ultimos_30['Fechamento'], 
                color=self.cores['preco'], linewidth=2, label='Real')
        
        if 'valores_previstos' in previsao_dict:
            n_prev = len(previsao_dict['valores_previstos'])
            datas_futuras = pd.date_range(start=df.index[-1], periods=n_prev+1, freq='D')[1:]
            ax2.plot(datas_futuras, previsao_dict['valores_previstos'],
                    color=self.cores['previsao'], linewidth=2, 
                    linestyle='--', label='Previsão')
        
        ax2.set_title('Previsão de Curto Prazo', fontsize=12, fontweight='bold')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        # 3. Distribuição de retornos
        ax3 = fig.add_subplot(gs[1, 1])
        if 'Retorno_Diario' in df.columns:
            retornos = df['Retorno_Diario'].dropna()
            ax3.hist(retornos, bins=50, color=self.cores['preco'], 
                    alpha=0.7, edgecolor='white')
            ax3.axvline(retornos.mean(), color='red', linestyle='--', 
                       linewidth=2, label=f'Média: {retornos.mean():.4f}')
            ax3.set_title('Distribuição de Retornos', fontsize=12, fontweight='bold')
            ax3.set_xlabel('Retorno')
            ax3.set_ylabel('Frequência')
            ax3.legend()
        
        # 4. Volatilidade
        ax4 = fig.add_subplot(gs[2, 0])
        if 'Volatilidade_20' in df.columns:
            vol = df['Volatilidade_20'].dropna()
            ax4.plot(vol.index, vol, color=self.cores['tendencia'], linewidth=2)
            ax4.fill_between(vol.index, 0, vol, alpha=0.3, color=self.cores['tendencia'])
            ax4.set_title('Volatilidade Histórica (20d)', fontsize=12, fontweight='bold')
            ax4.set_ylabel('Volatilidade')
            ax4.grid(True, alpha=0.3)
        
        # 5. Indicadores técnicos
        ax5 = fig.add_subplot(gs[2, 1])
        ultimos_60 = df.tail(60)
        ax5.plot(ultimos_60.index, ultimos_60['Fechamento'], 
                color=self.cores['preco'], linewidth=2, label='Preço')
        if 'BB_Superior' in df.columns:
            ax5.plot(ultimos_60.index, ultimos_60['BB_Superior'], 
                    color='red', linestyle='--', alpha=0.6, label='BB Superior')
            ax5.plot(ultimos_60.index, ultimos_60['BB_Inferior'], 
                    color='green', linestyle='--', alpha=0.6, label='BB Inferior')
        ax5.set_title('Bandas de Bollinger', fontsize=12, fontweight='bold')
        ax5.legend()
        ax5.grid(True, alpha=0.3)
        
        fig.suptitle('PrevisorPetroleo - Dashboard Completo\nAutor: Luiz Tiago Wilcke', 
                    fontsize=18, fontweight='bold')
        
        if salvar_como:
            plt.savefig(salvar_como, dpi=300, bbox_inches='tight')
            print(f"✓ Dashboard salvo: {salvar_como}")
        else:
            plt.show()
        
        plt.close()


# Teste do módulo
if __name__ == "__main__":
    print("🎨 Testando GeradorGraficos...\n")
    
    gerador = GeradorGraficos(estilo='dark')
    
    # Dados de teste
    datas = pd.date_range('2020-01-01', periods=365, freq='D')
    precos = 70 + np.cumsum(np.random.randn(365) * 2)
    
    # Teste gráfico simples
    gerador.grafico_serie_temporal(datas, precos, 
                                   titulo="Teste - Preço do Petróleo")
    
    print("✓ Teste concluído!")
