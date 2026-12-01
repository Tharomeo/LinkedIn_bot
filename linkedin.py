"""Etapa 5: publicar no LinkedIn pela API oficial (Posts API + Images API)."""

API = "https://api.linkedin.com"


def _headers() -> dict:
    """Authorization: Bearer <token>, LinkedIn-Version: AAAAMM, X-Restli-Protocol-Version: 2.0.0"""
    raise NotImplementedError


def upload_image(path: str) -> str:
    """Sobe a imagem e retorna o URN (urn:li:image:...).

    1. POST /rest/images?action=initializeUpload  (owner = urn:li:person:{LINKEDIN_PERSON_ID})
    2. PUT do binário na uploadUrl recebida
    """
    raise NotImplementedError


def publish(texto: str, image_urn: str) -> str:
    """POST /rest/posts com o texto e o image_urn. Retorna o id do post (header x-restli-id).

    Trate 401 com uma mensagem clara: o token expira em 60 dias.
    """
    raise NotImplementedError
