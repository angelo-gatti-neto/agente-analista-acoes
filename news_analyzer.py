# /agente_analista_acoes/news_analyzer.py

import config
from newsapi import NewsApiClient
from textblob import TextBlob
from datetime import datetime, timedelta

def get_stock_news(ticker):
    """
    Busca notícias relacionadas a um ticker de ação.
    """
    # Remove o sufixo .SA para buscar notícias (ex: PETR4.SA -> PETR4)
    query = ticker.split('.')[0]
    
    print(f"Buscando notícias para {query}...")
    
    # Inicializa o cliente da API
    try:
        newsapi = NewsApiClient(api_key=config.NEWS_API_KEY)
    except Exception as e:
        print(f"Erro ao inicializar a NewsAPI. Verifique sua chave de API. Erro: {e}")
        return None

    # Define o período de busca (últimos 7 dias)
    from_date = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
    
    # Busca as notícias
    try:
        all_articles = newsapi.get_everything(
            q=query,
            language='pt',
            sort_by='relevancy',
            from_param=from_date,
            page_size=10 # Limita a 10 artigos para simplicidade
        )
    except Exception as e:
        print(f"Ocorreu um erro ao buscar as notícias: {e}")
        print("Verifique se sua chave de API está correta e se o plano permite buscas.")
        return None

    if not all_articles['articles']:
        print("Nenhuma notícia encontrada.")
        return None

    print(f"Encontradas {len(all_articles['articles'])} notícias.")
    return all_articles['articles']

def analyze_sentiment(articles):
    """
    Analisa o sentimento dos títulos das notícias.
    Retorna a polaridade média e uma lista de notícias com seu sentimento.
    """
    if not articles:
        return 0, []

    print("Analisando sentimento das notícias...")
    analyzed_articles = []
    total_polarity = 0

    for article in articles:
        title = article['title']
        # TextBlob não tem um bom suporte nativo para português, 
        # mas funciona razoavelmente para polaridade.
        analysis = TextBlob(title)
        
        # A polaridade varia de -1 (negativo) a 1 (positivo)
        polarity = analysis.sentiment.polarity
        total_polarity += polarity
        
        if polarity > 0.1:
            sentiment = 'Positivo'
        elif polarity < -0.1:
            sentiment = 'Negativo'
        else:
            sentiment = 'Neutro'
            
        analyzed_articles.append({
            'title': title,
            'url': article['url'],
            'sentiment_score': polarity,
            'sentiment_label': sentiment
        })
    
    # Calcula a média de sentimento
    average_polarity = total_polarity / len(articles)
    
    print("Análise de sentimento concluída!")
    return average_polarity, analyzed_articles

if __name__ == '__main__':
    # Teste rápido do módulo
    ticker_teste = 'PETR4.SA'
    noticias = get_stock_news(ticker_teste)
    if noticias:
        media_sentimento, noticias_analisadas = analyze_sentiment(noticias)
        print(f"\n--- Análise de Sentimento para {ticker_teste} ---")
        print(f"Sentimento Médio (Polaridade): {media_sentimento:.2f}")
        for noticia in noticias_analisadas[:3]: # Mostra as 3 primeiras
            print(f"  - Título: {noticia['title']}")
            print(f"    Sentimento: {noticia['sentiment_label']} ({noticia['sentiment_score']:.2f})")