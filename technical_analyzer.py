# /agente_analista_acoes/technical_analyzer.py

import talib
import pandas as pd

def analyze_technicals(historical_data):
    """
    Realiza a análise técnica calculando indicadores.
    """
    if historical_data is None or historical_data.empty:
        return None

    print("Calculando indicadores técnicos...")
    analysis = {}
    
    # Médias Móveis
    analysis['MME_9'] = talib.EMA(historical_data['Close'], timeperiod=9).iloc[-1]
    analysis['MME_21'] = talib.EMA(historical_data['Close'], timeperiod=21).iloc[-1]
    
    # IFR (Índice de Força Relativa)
    analysis['IFR_14'] = talib.RSI(historical_data['Close'], timeperiod=14).iloc[-1]
    
    # Bandas de Bollinger
    upper, middle, lower = talib.BBANDS(historical_data['Close'], timeperiod=20)
    analysis['BB_Upper'] = upper.iloc[-1]
    analysis['BB_Middle'] = middle.iloc[-1]
    analysis['BB_Lower'] = lower.iloc[-1]

    # Último Preço de Fechamento
    last_close = historical_data['Close'].iloc[-1]
    analysis['Ultimo_Preco'] = last_close
    
    # Gerando recomendação simples baseada nos indicadores
    recommendation = "NEUTRO"
    if last_close > analysis['MME_21'] and analysis['IFR_14'] < 70:
        recommendation = "COMPRA"
    elif last_close < analysis['MME_21'] and analysis['IFR_14'] > 30:
        recommendation = "VENDA"
    
    if analysis['IFR_14'] > 70:
        recommendation += " (SOBRECOMPRADO)"
    elif analysis['IFR_14'] < 30:
        recommendation += " (SOBREVENDIDO)"
        
    analysis['Recomendacao_Tecnica'] = recommendation
    
    print("Análise técnica concluída!")
    return analysis

if __name__ == '__main__':
    # Teste rápido do módulo
    from data_collector import get_historical_data
    ticker_teste = 'VALE3.SA'
    dados_historicos = get_historical_data(ticker_teste)
    if dados_historicos is not None:
        analise_tecnica = analyze_technicals(dados_historicos)
        print("\n--- Análise Técnica ---")
        for chave, valor in analise_tecnica.items():
            print(f"{chave}: {valor:.2f}" if isinstance(valor, float) else f"{chave}: {valor}")