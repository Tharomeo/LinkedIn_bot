"""Etapa 3: gerar a imagem do post (card) com o Pillow."""

from config import IMAGE_SIZE


def make_image(titulo: str, path: str) -> str:
    """Desenha um card IMAGE_SIZE com o título e salva em path. Retorna o path.

    Pistas:
    - Image.new("RGB", IMAGE_SIZE, cor_fundo); ImageDraw.Draw(img)
    - fonte: ImageFont.truetype("arial.ttf", tamanho) no Windows
      (ou coloque um .ttf na pasta assets/ para não depender do sistema)
    - quebra de linha: textwrap.wrap(titulo, width=N)
    - medir texto para centralizar: draw.textbbox((0, 0), linha, font=fonte)
    - adicione seu @ ou nome no rodapé para dar identidade
    """
    raise NotImplementedError


if __name__ == "__main__":
    print(make_image("A IA não vai te substituir, mas quem usa IA vai", "teste.png"))
