# /agente_analista_acoes/data_collector.py

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

def get_historical_data(ticker, period='1y'):
    """
    Busca os dados históricos de um ativo.
    """
    print(f"Buscando dados históricos para {ticker}...")
    stock = yf.Ticker(ticker)
    data = stock.history(period=period)
    if data.empty:
        print(f"Não foram encontrados dados históricos para {ticker}.")
        return None
    print("Dados históricos obtidos com sucesso!")
    return data

def get_fundamental_data(ticker):
    """
    Busca os dados fundamentais de um ativo.
    """
    print(f"Buscando dados fundamentalistas para {ticker}...")
    stock = yf.Ticker(ticker)
    info = stock.info
    if not info or 'symbol' not in info:
        print(f"Não foram encontrados dados fundamentalistas para {ticker}.")
        return None
        
    # Selecionando alguns indicadores fundamentalistas chave
    fundamental_data = {
        'P/L (priceToEarningsTrailing)': info.get('trailingPE'),
        'P/VP (priceToBook)': info.get('priceToBook'),
        'Dividend Yield': info.get('dividendYield', 0) * 100 if info.get('dividendYield') else 0,
        'ROE (returnOnEquity)': info.get('returnOnEquity', 0) * 100 if info.get('returnOnEquity') else 0,
        'Dívida/Patrimônio (debtToEquity)': info.get('debtToEquity'),
        'Margem Líquida (profitMargins)': info.get('profitMargins', 0) * 100 if info.get('profitMargins') else 0,
        'Setor': info.get('sector'),
        'Website': info.get('website'),
        'Resumo da Empresa': info.get('longBusinessSummary')
    }
    print("Dados fundamentalistas obtidos com sucesso!")
    return fundamental_data

if __name__ == '__main__':
    # Teste rápido do módulo
    ticker_teste = 'PETR4.SA'
    dados_historicos = get_historical_data(ticker_teste)
    if dados_historicos is not None:
        print("\n--- Dados Históricos (últimos 5 dias) ---")
        print(dados_historicos.tail())

    dados_fundamentais = get_fundamental_data(ticker_teste)
    if dados_fundamentais is not None:
        print("\n--- Dados Fundamentalistas ---")
        for chave, valor in dados_fundamentais.items():
            print(f"{chave}: {valor}")