"""Etapa 4: preview e aprovação no terminal."""


def choose_news(news: list[dict]) -> dict | None:
    """Lista as notícias numeradas e pede para escolher. 0 = tema geral (retorna None)."""
    raise NotImplementedError


def review(texto: str, image_path: str) -> tuple[str, str | None]:
    """Mostra o texto, abre a imagem e pergunta o que fazer.

    Retorna (acao, dado):
      ("aprovar", None)
      ("regerar_texto", feedback_opcional)
      ("regerar_imagem", None)
      ("editar", texto_editado)
      ("cancelar", None)

    Pistas:
    - abrir imagem no Windows: os.startfile(image_path)
    - editar: salve o texto num .txt, abra com subprocess.run(["notepad", arquivo])
      (o run espera o Notepad fechar) e leia o arquivo de volta
    """
    raise NotImplementedError
