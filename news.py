"""Etapa 1: buscar notícias de IA nos feeds RSS."""

import html
import re
from datetime import datetime

import feedparser

from config import FEEDS, MAX_NEWS


def _clean(texto: str | None) -> str:
    """Remove tags HTML e converte entidades (&amp; -> &)."""
    texto = re.sub(r"<[^>]+>", "", texto or "")
    return html.unescape(texto).strip()


def _date(entry) -> datetime:
    """Data de publicação (ou atualização). Sem data, vai para o fim da lista."""
    t = entry.get("published_parsed") or entry.get("updated_parsed")
    return datetime(*t[:6]) if t else datetime.min


def fetch_news() -> list[dict]:
    """Lê todos os FEEDS e devolve as MAX_NEWS notícias mais recentes.

    Cada item: {"titulo": str, "link": str, "resumo": str, "data": datetime}
    """
    noticias = []
    vistos = set()

    for url in FEEDS:
        feed = feedparser.parse(url)
        # bozo sozinho não basta: às vezes o XML tem defeito mas as notícias vêm
        if feed.bozo and not feed.entries:
            print(f"[aviso] feed falhou: {url}")
            continue

        for e in feed.entries:
            link = e.get("link", "")
            if link in vistos:
                continue
            vistos.add(link)

            noticias.append({
                "titulo": _clean(e.get("title")),
                "link": link,
                "resumo": _clean(e.get("summary"))[:300],
                "data": _date(e),
            })

    noticias.sort(key=lambda n: n["data"], reverse=True)
    return noticias[:MAX_NEWS]


if __name__ == "__main__":
    # Teste isolado: python news.py
    for i, n in enumerate(fetch_news(), 1):
        print(f"{i}. {n['titulo']}\n   {n['link']}\n")
