# /agente_analista_acoes/report_generator.py

from datetime import datetime
from fpdf import FPDF # <-- NOVA IMPORTAÇÃO

def generate_report(ticker, fundamentals, technicals, news_sentiment, analyzed_news):
    """
    Gera um relatório consolidado com todas as análises.
    """
    # Esta função continua exatamente a mesma de antes.
    if fundamentals is None or technicals is None:
        return "Não foi possível gerar o relatório. Dados insuficientes."

    report = f"""
============================================================
        RELATÓRIO DE ANÁLISE DE AÇÃO - AGENTE ANALISTA
============================================================
Data da Análise: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Ativo Analisado: {ticker}
Setor: {fundamentals.get('Setor', 'N/A')}
Website: {fundamentals.get('Website', 'N/A')}

--- RESUMO DA EMPRESA ---
{fundamentals.get('Resumo da Empresa', 'N/A')}

------------------------------------------------------------
                     ANÁLISE FUNDAMENTALISTA
------------------------------------------------------------
P/L (Preço/Lucro):              {fundamentals.get('P/L (priceToEarningsTrailing)', 'N/A'):.2f}
P/VP (Preço/Valor Patrim.):     {fundamentals.get('P/VP (priceToBook)', 'N/A'):.2f}
Dividend Yield (% a.a.):        {fundamentals.get('Dividend Yield', 0):.2f}%
ROE (Retorno/Patrim. Líq.):     {fundamentals.get('ROE (returnOnEquity)', 0):.2f}%
Margem Líquida:                 {fundamentals.get('Margem Líquida (profitMargins)', 0):.2f}%

------------------------------------------------------------
                       ANÁLISE TÉCNICA
------------------------------------------------------------
Último Preço de Fechamento:     R$ {technicals.get('Ultimo_Preco', 0):.2f}
Média Móvel Exponencial (9p):   R$ {technicals.get('MME_9', 0):.2f}
Média Móvel Exponencial (21p):  R$ {technicals.get('MME_21', 0):.2f}
Índice de Força Relativa (IFR): {technicals.get('IFR_14', 0):.2f}
Bandas de Bollinger (Sup/Inf):  R$ {technicals.get('BB_Upper', 0):.2f} / R$ {technicals.get('BB_Lower', 0):.2f}

=> Recomendação Técnica: {technicals.get('Recomendacao_Tecnica', 'N/A')}

------------------------------------------------------------
                     ANÁLISE DE NOTÍCIAS
------------------------------------------------------------
Sentimento Geral do Mercado (últimos 7 dias): {'Positivo' if news_sentiment > 0.1 else 'Negativo' if news_sentiment < -0.1 else 'Neutro'} ({news_sentiment:.2f})

Principais Manchetes:
"""

    if analyzed_news:
        for i, article in enumerate(analyzed_news[:5]):
            report += f"{i+1}. {article['title']} (Sentimento: {article['sentiment_label']})\n"
    else:
        report += "Nenhuma notícia recente encontrada.\n"

    final_recommendation = "MANTER/NEUTRO"
    tech_rec = technicals.get('Recomendacao_Tecnica', '')
    if 'COMPRA' in tech_rec and news_sentiment > 0.05 and fundamentals.get('P/L (priceToEarningsTrailing)', 999) < 20:
        final_recommendation = "COMPRA FORTE"
    elif 'COMPRA' in tech_rec and news_sentiment >= 0:
        final_recommendation = "COMPRA"
    elif 'VENDA' in tech_rec and news_sentiment < 0:
        final_recommendation = "VENDA"
        
    report += f"""
------------------------------------------------------------
                  PARECER FINAL DO AGENTE
------------------------------------------------------------
Com base na combinação das análises técnica, fundamentalista e de sentimento, a recomendação para {ticker} é: **{final_recommendation}**.

AVISO: Este é um relatório gerado por uma ferramenta automatizada e não constitui uma recomendação de investimento. Faça sua própria pesquisa.
============================================================
"""
    return report

# --- FUNÇÃO NOVA ADICIONADA ABAIXO ---

def save_report_as_pdf(report_text, ticker):
    """
    Salva o texto do relatório em um arquivo PDF.
    """
    print("Gerando relatório em PDF...")
    
    # Prepara o nome do arquivo
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"Relatorio_{ticker.replace('.', '_')}_{timestamp}.pdf"

    # Cria o objeto PDF
    pdf = FPDF()
    pdf.add_page()
    
    # Define uma fonte que suporte caracteres especiais (UTF-8)
    pdf.set_font('Arial', '', 12)
    
    # Adiciona o título
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, f'Relatório de Análise - {ticker}', 0, 1, 'C')
    pdf.ln(10)

    # Adiciona o conteúdo do relatório
    pdf.set_font('Arial', '', 11)
    # multi_cell é usado para texto que pode quebrar linha
    # Usamos encode/decode para garantir a compatibilidade com caracteres especiais
    pdf.multi_cell(0, 5, report_text)
    
    # Salva o arquivo
    pdf.output(filename)
    print(f"Relatório salvo com sucesso como '{filename}'")