"""Etapa 1: buscar notícias de IA nos feeds RSS."""

from config import FEEDS, MAX_NEWS


def fetch_news() -> list[dict]:
    """Lê todos os FEEDS e devolve as MAX_NEWS notícias mais recentes.

    Cada item: {"titulo": str, "link": str, "resumo": str, "data": datetime}

    Pistas:
    - feedparser.parse(url) devolve um objeto com .entries
    - cada entry tem .title, .link, .summary e .published_parsed
    - published_parsed é um time.struct_time; converta para datetime para ordenar
    - um feed fora do ar não pode derrubar o bot: trate cada feed isolado
    - o resumo costuma vir com HTML; limpe antes de devolver
    """
    raise NotImplementedError


if __name__ == "__main__":
    # Teste isolado: python news.py
    for i, n in enumerate(fetch_news(), 1):
        print(f"{i}. {n['titulo']}\n   {n['link']}\n")
