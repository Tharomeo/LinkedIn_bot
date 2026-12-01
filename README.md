# LinkedIn Bot

Bot em Python que, a cada execução, busca notícias de IA, gera um post (texto + imagem) e só publica no LinkedIn depois da sua aprovação no terminal.

## Fluxo

1. Busca notícias de IA em feeds RSS
2. Você escolhe uma notícia (ou tema geral)
3. Gemini escreve o texto
4. Pillow gera a imagem
5. Preview: aprovar, regerar texto, regerar imagem, editar ou cancelar
6. Publica pela API oficial do LinkedIn

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
copy .env.example .env        # e preencha
```

## Uso

```bash
python bot.py --dry-run   # testa tudo sem publicar
python bot.py             # publica de verdade
```

## Roadmap

- [x] Etapa 1: `news.py` (RSS)
- [x] Etapa 2: `writer.py` (Gemini)
- [ ] Etapa 3: `image.py` (Pillow)
- [ ] Etapa 4: `approve.py` (preview e aprovação)
- [ ] Etapa 5: `linkedin.py` (OAuth + Images API + Posts API)
