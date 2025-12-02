"""
Módulo de Processamento de Dados  
Autor: Luiz Tiago Wilcke

Processa e prepara dados para modelagem
"""

import numpy as np
import pandas as pd
from scipy import stats

class ProcessadorDados:
    """Processa e transforma dados para análise"""
    
    def __init__(self):
        pass
    
    def calcular_retornos(self, precos):
        """Calcula retornos logarítmicos"""
        if isinstance(precos, pd.Series):
            return np.log(precos / precos.shift(1)).dropna()
        else:
            return np.log(precos[1:] / precos[:-1])
    
    def calcular_volatilidade_movel(self, precos, janela=20):
        """Calcula volatilidade movel (desvio padrão dos retornos)"""
        retornos = self.calcular_retornos(precos)
        return retornos.rolling(window=janela).std() * np.sqrt(252)  # Anualizada
    
    def detectar_outliers(self, dados, metodo='iqr', threshold=1.5):
        """
        Detecta outliers usando IQR ou Z-score
        
        Args:
            dados: array ou Series
            metodo: 'iqr' ou 'zscore'
            threshold: 1.5 para IQR, 3 para zscore
        """
        if metodo == 'iqr':
            Q1 = np.percentile(dados, 25)
            Q3 = np.percentile(dados, 75)
            IQR = Q3 - Q1
            limite_inferior = Q1 - threshold * IQR
            limite_superior = Q3 + threshold * IQR
            outliers = (dados < limite_inferior) | (dados > limite_superior)
        else:  # zscore
            z_scores = np.abs(stats.zscore(dados))
            outliers = z_scores > threshold
        
        return outliers
    
    def normalizar_dados(self, dados, metodo='minmax'):
        """
        Normaliza dados
        
        Args:
            metodo: 'minmax' (0-1) ou 'zscore' (média=0, std=1)
        """
        if metodo == 'minmax':
            minimo = np.min(dados)
            maximo = np.max(dados)
            return (dados - minimo) / (maximo - minimo + 1e-8)
        else:  # zscore
            media = np.mean(dados)
            std = np.std(dados)
            return (dados - media) / (std + 1e-8)
    
    def criar_indicadores_tecnicos(self, df):
        """
        Adiciona indicadores técnicos ao DataFrame
        
        Args:
            df: DataFrame com coluna 'Fechamento'
        Returns:
            DataFrame com indicadores adicionados
        """
        df_out = df.copy()
        precos = df['Fechamento']
        
        # Médias Móveis
        df_out['MM_20'] = precos.rolling(window=20).mean()
        df_out['MM_50'] = precos.rolling(window=50).mean()
        df_out['MM_200'] = precos.rolling(window=200).mean()
        
        # Exponencial
        df_out['EMA_12'] = precos.ewm(span=12).mean()
        df_out['EMA_26'] = precos.ewm(span=26).mean()
        
        # RSI (Relative Strength Index)
        delta = precos.diff()
        ganho = delta.where(delta > 0, 0).rolling(window=14).mean()
        perda = -delta.where(delta < 0, 0).rolling(window=14).mean()
        rs = ganho / (perda + 1e-8)
        df_out['RSI'] = 100 - (100 / (1 + rs))
        
        # Bandas de Bollinger
        mm20 = df_out['MM_20']
        std20 = precos.rolling(window=20).std()
        df_out['BB_Superior'] = mm20 + 2 * std20
        df_out['BB_Inferior'] = mm20 - 2 * std20
        
        # Retornos
        df_out['Retorno_Diario'] = self.calcular_retornos(precos)
        
        # Volatilidade
        df_out['Volatilidade_20'] = self.calcular_volatilidade_movel(precos, 20)
        
        return df_out.dropna()
    
    def preparar_para_ml(self, df, colunas_features, coluna_target, janela_lag=5):
        """
        Prepara dados para machine learning com lags
        
        Args:
            df: DataFrame
            colunas_features: lista de colunas a usar como features
            coluna_target: coluna target (previsão)
            janela_lag: quantos lags criar
        """
        df_ml = df[colunas_features + [coluna_target]].copy()
        
        # Criar lags
        for col in colunas_features:
            for lag in range(1, janela_lag + 1):
                df_ml[f'{col}_lag{lag}'] = df_ml[col].shift(lag)
        
        # Remover NaNs
        df_ml = df_ml.dropna()
        
        # Separar X e y
        feature_cols = [c for c in df_ml.columns if c != coluna_target]
        X = df_ml[feature_cols].values
        y = df_ml[coluna_target].values
        
        return X, y, feature_cols


# Teste do módulo
if __name__ == "__main__":
    # Dados de exemplo
    datas = pd.date_range('2020-01-01', periods=500, freq='D')
    precos = 70 + np.cumsum(np.random.randn(500) * 2)
    
    df = pd.DataFrame({
        'Data': datas,
        'Fechamento': precos
    })
    df.set_index('Data', inplace=True)
    
    processador = ProcessadorDados()
    
    # Adicionar indicadores
    df_processado = processador.criar_indicadores_tecnicos(df)
    
    print("📊 Indicadores técnicos criados:")
    print(df_processado.columns.tolist())
    print(f"\n🔍 Últimas 5 linhas:")
    print(df_processado.tail())
