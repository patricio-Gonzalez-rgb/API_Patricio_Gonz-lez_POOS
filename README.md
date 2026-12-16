# API_Patricio_Gonzalez_POOS

Aplicación de consola que consume https://jsonplaceholder.typicode.com con inicio de sesión.

## Ejecutar

python -m pip install -r requirements.txt
python main.py

La primera vez pide crear un usuario. La clave se guarda como hash bcrypt en 
usuarios.json.
POST, PUT y DELETE son simulados: la API no guarda los cambios.

En caso de no recordar su contraseña o usuario borre el archivo usuarios.json y cree otro usuario

## Indicadores

Indicador y Dónde se cumple

Solicitudes HTTP: negocio/cliente_api.py y negocio/negocio_.py

Respuestas JSON: negocio/cliente_api.py y presentación/presentacion_.py

Credenciales protegidas y acceso: negocio/autenticacion.py y presentación/login.py

Validación y saneamiento: auxiliares/validaciones.py y presentación/entradas.py
