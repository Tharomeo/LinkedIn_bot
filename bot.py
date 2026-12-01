"""Orquestrador: python bot.py [--dry-run]

Liga as etapas na ordem. Cada módulo pode ser testado sozinho antes.
"""

import argparse
import os
from datetime import datetime

from dotenv import load_dotenv

import approve
import image
import linkedin
import news
import writer
from config import OUTPUT_DIR


def main() -> None:
    parser = argparse.ArgumentParser(description="Gera e publica um post de IA no LinkedIn")
    parser.add_argument("--dry-run", action="store_true",
                        help="faz tudo, menos publicar")
    args = parser.parse_args()

    load_dotenv()

    run_dir = os.path.join(OUTPUT_DIR, datetime.now().strftime("%Y-%m-%d_%H%M%S"))
    os.makedirs(run_dir, exist_ok=True)
    image_path = os.path.join(run_dir, "post.png")

    noticia = approve.choose_news(news.fetch_news())

    post = writer.write_post(noticia)
    image.make_image(post["titulo_imagem"], image_path)

    while True:
        acao, dado = approve.review(post["texto"], image_path)

        if acao == "aprovar":
            break
        if acao == "cancelar":
            print("Cancelado. Nada foi publicado.")
            return
        if acao == "regerar_texto":
            post = writer.write_post(noticia, feedback=dado)
            image.make_image(post["titulo_imagem"], image_path)
        elif acao == "regerar_imagem":
            image.make_image(post["titulo_imagem"], image_path)
        elif acao == "editar":
            post["texto"] = dado

    with open(os.path.join(run_dir, "post.txt"), "w", encoding="utf-8") as f:
        f.write(post["texto"])

    if args.dry_run:
        print(f"[dry-run] Aprovado, mas não publicado. Arquivos em {run_dir}")
        return

    urn = linkedin.upload_image(image_path)
    post_id = linkedin.publish(post["texto"], urn)
    print(f"Publicado! {post_id}")


if __name__ == "__main__":
    main()
