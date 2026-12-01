"""Configurações que não são segredo. Segredos ficam no .env."""

# Feeds RSS de notícias de IA. Confirme no teste da etapa 1 se todos respondem.
FEEDS = [
    "https://techcrunch.com/category/artificial-intelligence/feed/",
    "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml",
    "https://www.technologyreview.com/topic/artificial-intelligence/feed",
]

MAX_NEWS = 5            # quantas notícias mostrar para você escolher
POST_MAX_CHARS = 900    # tamanho alvo do texto
IMAGE_SIZE = (1200, 1200)
OUTPUT_DIR = "output"   # onde ficam texto e imagem de cada execução
