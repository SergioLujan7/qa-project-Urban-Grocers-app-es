# Proyecto Urban Grocers



Markdown

\# Proyecto de Automatización de Pruebas - Creación de Kits en Urban Grocers



Este proyecto contiene un conjunto de pruebas automatizadas escritas en Python utilizando el framework `pytest` y la librería `requests` para verificar la API de creación de kits personales en la aplicación \*\*Urban Grocers\*\*.



\## Estructura del proyecto



\- `configuration.py`: Almacena la URL base del servidor y las rutas relativas de los endpoints.

\- `data.py`: Contiene los cuerpos de solicitud predeterminados y los encabezados.

\- `sender\_stand\_request.py`: Contiene las funciones para enviar las solicitudes HTTP (`POST`).

\- `create\_kit\_name\_kit\_test.py`: Contiene los casos de prueba automatizados y las funciones auxiliares de aserción.

\- `.gitignore`: Especifica los archivos y carpetas que Git debe ignorar.

\- `README.md`: Documentación e instrucciones del proyecto.



\## Requisitos previos



\- PyCharm 2026.2.1

\- Administrador de paquetes `pip`



\## Instalación de dependencias



Instala las bibliotecas necesarias ejecutando:



```bash

pip install requests pytest

