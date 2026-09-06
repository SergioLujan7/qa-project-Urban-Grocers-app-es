import requests
import configuration
import data


def post_new_user(body):
    """Envía una solicitud POST para crear un nuevo usuario."""
    return requests.post(
        configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
        json=body,
        headers=data.headers
    )


def post_new_client_kit(kit_body, auth_token):
    """Envía una solicitud POST para crear un kit personal para el usuario autenticado."""
    # Copia de seguridad de los encabezados
    headers_dict = data.headers.copy()
    headers_dict["Authorization"] = f"Bearer {auth_token}"

    return requests.post(
        configuration.URL_SERVICE + configuration.KITS_PATH,
        json=kit_body,
        headers=headers_dict
    )
