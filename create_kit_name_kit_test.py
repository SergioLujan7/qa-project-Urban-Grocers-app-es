import sender_stand_request
import data


def get_new_user_token():
    """Crea un nuevo usuario y obtiene su token de autenticación (authToken)."""
    user_body = data.user_body.copy()
    response = sender_stand_request.post_new_user(user_body)
    return response.json()["authToken"]


def get_kit_body(name):
    """Devuelve un diccionario modificado con el nombre del kit especificado."""
    current_body = data.kit_body.copy()
    current_body["name"] = name
    return current_body


def positive_assert(name):
    """Aserción para pruebas positivas (Código de estado 201 y nombre correcto)."""
    kit_body = get_kit_body(name)
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)

    assert response.status_code == 201
    assert response.json()["name"] == name


def negative_assert_code_400(name):
    """Aserción para pruebas negativas (Código de estado 400)."""
    kit_body = get_kit_body(name)
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)

    assert response.status_code == 400


# --- Pruebas de la lista de comprobación ---

# Prueba 1: El número permitido de caracteres (1)
def test_create_kit_1_letter_in_name_get_success_response():
    positive_assert("a")


# Prueba 2: El número permitido de caracteres (511)
def test_create_kit_511_letter_in_name_get_success_response():
    positive_assert("A" * 511)


# Prueba 3: El número de caracteres es menor que el permitido (0)
def test_create_kit_empty_name_get_error_response():
    negative_assert_code_400("")


# Prueba 4: El número de caracteres es mayor que el permitido (512)
def test_create_kit_512_letter_in_name_get_error_response():
    negative_assert_code_400("A" * 512)


# Prueba 5: Se permiten caracteres especiales
def test_create_kit_has_special_symbol_in_name_get_success_response():
    positive_assert('"№%@",')


# Prueba 6: Se permiten espacios
def test_create_kit_has_space_in_name_get_success_response():
    positive_assert(" A aа ")


# Prueba 7: Se permiten números
def test_create_kit_has_number_in_name_get_success_response():
    positive_assert("123")


# Prueba 8: El parámetro no se pasa en la solicitud
def test_create_kit_no_name_get_error_response():
    kit_body = {}
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)
    assert response.status_code == 400


# Prueba 9: Se pasa un tipo de parámetro diferente (número)
def test_create_kit_has_number_type_name_get_error_response():
    kit_body = get_kit_body(123)
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)
    assert response.status_code == 400