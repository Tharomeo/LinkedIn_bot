"""Etapa 2: gerar o texto do post com o Gemini."""


def write_post(news: dict | None, feedback: str | None = None) -> dict:
    """Gera o post a partir de uma notícia (ou de um tema geral de IA se news for None).

    feedback: instrução extra quando você pede para regerar ("mais curto", "menos formal").

    Retorna: {"texto": str, "titulo_imagem": str}

    Pistas:
    - SDK: from google import genai; client = genai.Client()  (lê GEMINI_API_KEY do ambiente)
    - peça a resposta em JSON e valide as duas chaves antes de devolver
    - o prompt é a parte mais importante: tom, tamanho (POST_MAX_CHARS),
      gancho na primeira linha, uma opinião sua, 3 a 5 hashtags, sem travessão
    - titulo_imagem: frase curta (até ~8 palavras) para o card
    """
    raise NotImplementedError


if __name__ == "__main__":
    # Teste isolado com uma notícia falsa
    fake = {"titulo": "Exemplo de notícia de IA", "link": "https://exemplo.com",
            "resumo": "Resumo de teste."}
    print(write_post(fake))
