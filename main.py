# /agente_analista_acoes/main.py

import data_collector
import technical_analyzer
import news_analyzer
import report_generator

def main():
    print("--- Agente Analista de Ações ---")
    
    while True:
        ticker = input("Digite o ticker da ação que deseja analisar (ex: PETR4.SA) ou 'sair' para terminar: ").upper()
        
        if ticker.lower() == 'sair':
            break

        print("\nIniciando análise completa...")

        # 1. Coleta de Dados
        historical_data = data_collector.get_historical_data(ticker)
        fundamental_data = data_collector.get_fundamental_data(ticker)

        if historical_data is None or fundamental_data is None:
            print(f"Não foi possível obter todos os dados para {ticker}. Tente outro ativo.\n")
            continue

        # 2. Análise Técnica
        technical_analysis = technical_analyzer.analyze_technicals(historical_data)

        # 3. Análise de Notícias
        articles = news_analyzer.get_stock_news(ticker)
        avg_sentiment, analyzed_articles = news_analyzer.analyze_sentiment(articles)

        # 4. Geração do Relatório de Texto
        final_report = report_generator.generate_report(
            ticker,
            fundamental_data,
            technical_analysis,
            avg_sentiment,
            analyzed_articles
        )

        # 5. Exibição do Relatório
        print(final_report)

        # 6. Salvar o Relatório em PDF  <-- NOVA ETAPA
        report_generator.save_report_as_pdf(final_report, ticker)
        
        print("\nAnálise concluída.\n")

    print("Agente Analista de Ações encerrado.")

if __name__ == "__main__":
    main()