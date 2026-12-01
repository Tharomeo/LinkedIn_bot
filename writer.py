"""Etapa 2: gerar o texto do post com o Gemini."""

import json
import re

from google import genai

from config import GEMINI_MODEL, POST_MAX_CHARS

SCHEMA = {
    "type": "object",
    "properties": {
        "texto": {"type": "string"},
        "titulo_imagem": {"type": "string"},
    },
    "required": ["texto", "titulo_imagem"],
}

ESTILO = f"""Você escreve posts de LinkedIn para a Thais, desenvolvedora de automação e web
que trabalha com IA no dia a dia. Escreva em português do Brasil, na primeira pessoa.

Regras do texto:
- Primeira linha é um gancho curto que faz a pessoa querer clicar em "ver mais".
- Explique a notícia em linguagem simples, sem exagero nem sensacionalismo.
- Traga uma opinião ou reflexão prática da Thais (impacto para devs, empresas ou usuários).
- Termine com uma pergunta para gerar comentários.
- Parágrafos curtos, separados por linha em branco. No máximo 2 emojis.
- Entre 3 e 5 hashtags na última linha.
- No máximo {POST_MAX_CHARS} caracteres no total.
- Nunca use travessão (—) nem meia-risca (–).

Regras do titulo_imagem:
- Frase curta e impactante, até 8 palavras, em português, sem hashtags e sem emoji.
"""


def _prompt(news: dict | None, feedback: str | None) -> str:
    if news:
        base = (f"Escreva um post sobre esta notícia.\n\n"
                f"Título: {news['titulo']}\n"
                f"Resumo: {news.get('resumo', '')}\n"
                f"Link: {news['link']}\n\n"
                f"Não inclua links no texto.")
    else:
        base = ("Escreva um post sobre um tema relevante de IA para profissionais de tecnologia "
                "(por exemplo: produtividade com IA, automação, agentes, boas práticas).")
    if feedback:
        base += f"\n\nAjuste pedido pela Thais em relação à versão anterior: {feedback}"
    return base


def write_post(news: dict | None, feedback: str | None = None) -> dict:
    """Gera o post a partir de uma notícia (ou de um tema geral de IA se news for None).

    feedback: instrução extra quando você pede para regerar ("mais curto", "menos formal").

    Retorna: {"texto": str, "titulo_imagem": str}
    """
    client = genai.Client()  # lê GEMINI_API_KEY do ambiente

    resp = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=_prompt(news, feedback),
        config={
            "system_instruction": ESTILO,
            "response_mime_type": "application/json",
            "response_json_schema": SCHEMA,
        },
    )

    post = json.loads(resp.text)
    for chave in ("texto", "titulo_imagem"):
        if not post.get(chave, "").strip():
            raise ValueError(f"Resposta do Gemini sem '{chave}': {resp.text}")

    # garantia extra: troca travessões que escaparem do prompt
    for chave in post:
        post[chave] = re.sub(r"\s*[—–]\s*", ", ", post[chave]).strip()

    return post


if __name__ == "__main__":
    # Teste isolado: python writer.py
    from dotenv import load_dotenv

    from news import fetch_news

    load_dotenv()
    noticia = fetch_news()[0]
    print(f"Notícia: {noticia['titulo']}\n")
    post = write_post(noticia)
    print(f"[titulo_imagem] {post['titulo_imagem']}\n")
    print(post["texto"])
    print(f"\n({len(post['texto'])} caracteres)")
