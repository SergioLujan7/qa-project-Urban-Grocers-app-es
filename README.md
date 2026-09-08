Proyecto de Automatización de Pruebas: Creación de Kits en Urban Grocers

Descripción y objetivo del proyecto
Este proyecto tiene como objetivo automatizar las pruebas de API para el endpoint de creación de kits de productos en la aplicación "Urban Grocers". 

El flujo de trabajo automatizado realiza las siguientes acciones:
1. Creación de un nuevo usuario: Envía una solicitud HTTP POST para registrar un usuario único en la base de datos.
2. Obtención del token de autenticación (`authToken`): Extrae el token retornado por la API tras la creación exitosa del usuario.
3. Creación de un kit personal: Genera kits asociados al usuario pasando el token obtenido en el encabezado `Authorization`.
4. Ejecución de escenarios de prueba: Ejecuta 9 escenarios sobre la validación del campo `name` en el cuerpo de la solicitud del kit (límites de caracteres, caracteres especiales, tipos de datos, parámetros ausentes, etc.).
5. Validación de respuestas: Verifica que las respuestas HTTP y el cuerpo JSON retornados por la API coincidan con los requisitos de la aplicación.

---

Tecnologías utilizadas
- Lenguaje de programación: Python
- Framework de pruebas: Pytest
- Librería HTTP:** Requests
- Arquitectura de API: API REST (formato JSON)
- Control de versiones: Git y GitHub

---

Estructura del proyecto

El proyecto está organizado de manera modular para separar la configuración, los datos, la lógica de las peticiones HTTP y las aserciones de prueba:

- configuration.py: Contiene la URL base del servidor activo de Urban Grocers y las rutas relativas (`paths`) de los endpoints (`/api/v1/users` y `/api/v1/kits`).
- data.py: Almacena los encabezados predeterminados (`headers`) y las estructuras base de los cuerpos de solicitud (`user_body` y `kit_body`) en formato de diccionarios Python.
- sender_stand_request.py: Contiene las funciones encargadas de construir y ejecutar las peticiones HTTP (`POST`) al servidor web.
- create_kit_name_kit_test.py: Archivo principal de pruebas. Contiene las funciones de apoyo para la gestión de tokens/cuerpos, las funciones de aserción y los 9 casos de prueba ejecutables con Pytest.
- .gitignore: Especifica los archivos y carpetas temporales (entornos virtuales, cachés de Python y Pytest) que deben ser excluidos del control de versiones.
- README.md: Documentación del proyecto con instrucciones de instalación, ejecución y arquitectura.

---

Funciones principales

A continuación se describen las funciones implementadas para garantizar la modularidad y reutilización del código:

- post_new_user(body) (en `sender_stand_request.py`)*: Envía una solicitud `POST` a la ruta `/api/v1/users` para registrar un nuevo usuario.
- post_new_client_kit(kit_body, auth_token) (en `sender_stand_request.py`): Copia los encabezados base, añade la cabecera `Authorization: Bearer <authToken>` y realiza una solicitud `POST` a la ruta `/api/v1/kits` para crear el kit.
- get_new_user_token() (en `create_kit_name_kit_test.py`)*: Ejecuta `post_new_user()` y extrae el valor del campo `authToken` de la respuesta JSON.
- get_kit_body(name) (en `create_kit_name_kit_test.py`): Hace una copia del diccionario base `kit_body` ubicado en `data.py` y actualiza el valor de la clave `name` sin modificar los datos de origen.
- positive_assert(name) (en `create_kit_name_kit_test.py`)*: Función auxiliar para casos de prueba exitosos. Verifica que la respuesta devuelva un código de estado `201 Created` y que el nombre del kit en la respuesta coincida con el enviado.
- negative_assert_code_400(name) (en `create_kit_name_kit_test.py`): Función auxiliar para casos de prueba donde se espera un error. Verifica que la respuesta devuelva un código de estado `400 Bad Request`.

---

Instalación

1. Clonar el repositorio:
      bash
   git clone [https://github.com/SergioLujan7/qa-project-Urban-Grocers-app-es.git](https://github.com/SergioLujan7/qa-project-Urban-Grocers-app-es.git)
   cd qa-project-Urban-Grocers-app-es
2. Instalar las dependencias requeridas:
Asegúrate de tener Python 3 instalado. Luego, ejecuta:
Bash
pip install requests pytest
3. Configuración de la URL del servidor:
Abre el archivo configuration.py y actualiza la constante URL_SERVICE con la URL activa de tu servidor de pruebas en Urban Grocers:
4. Para ejecutar la suite completa de pruebas e inspeccionar el resultado detallado de cada test en la consola, utiliza el siguiente comando:
Bash
pytest create_kit_name_kit_test.py -v

Resultados esperados
La suite de pruebas evalúa 9 escenarios sobre la lista de comprobación del campo name:

5 escenarios positivos:

1 caracter ("a") -> 201 Created

511 caracteres ("A" * 511) -> 201 Created

Caracteres especiales ("№%@,") -> 201 Created

Espacios incluidos (" A aа ") -> 201 Created

Números como cadena ("123") -> 201 Created

4 escenarios negativos:

Cadena vacía ("") -> Espera 400 Bad Request

512 caracteres ("A" * 512) -> Espera 400 Bad Request

Parámetro omitido ({}) -> Espera 400 Bad Request

Tipo de dato incorrecto (número en lugar de string, ej. 123) -> Espera 400 Bad Request

Nota sobre pruebas fallidas (FAILED): Es posible y esperado que algunas pruebas negativas fallen (muestren FAILED). Esto ocurre cuando el backend de la API acepta valores o formatos que, según los requisitos de negocio, deberían ser rechazados con un código HTTP 400. El reporte de FAILED en Pytest permite documentar un comportamiento incorrecto del sistema (bug).

Autoría
Autor: Sergio Antonio Luján de la Fuente

Proyecto desarrollado para la evaluación del Sprint de Automatización de Pruebas API.
