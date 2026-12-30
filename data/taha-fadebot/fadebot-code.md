# taha-fadebot/fadebot-code

## Resumen

FadeBot es un repositorio publicado en Hugging Face bajo el identificador `taha-fadebot/fadebot-code` que, segun la model card, no contiene un modelo de lenguaje sino una aplicacion web en Node.js para desplegar y gestionar bots de Python alojados en la plataforma FadeHost. La aplicacion permite subir un zip con el codigo del bot, controlar su estado (arranque, parada, reinicio), consultar logs, editar variables de entorno, obtener la URL publica y borrar el bot, todo desde el movil. El autor es la cuenta `taha-fadebot`.

La ficha se elabora por ser el repositorio encontrado en la busqueda, pero es importante advertir que no se trata de un modelo de IA en sentido estricto: no hay pesos, no hay tokenizador, no hay arquitectura de red neuronal ni datos de entrenamiento declarados. La pipeline figura como "no disponible", los idiomas como no disponibles y la licencia no esta especificada. El proyecto incluye un `Dockerfile` que escucha en el puerto 7860, pensado para ejecutarse en Hugging Face Spaces.

El interes actual del repositorio radica en su enfoque de seguridad de credenciales: en el modo `stateless` por defecto, el token de FadeHost se guarda en el `localStorage` del navegador y nunca en el servidor; en modo `server` (`SERVER_MODE=1`), los secretos se cifran con AES-256-GCM. Esta arquitectura puede servir como referencia para herramientas de despliegue de agentes y bots conversacionales de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo neuronal; aplicacion web Node.js) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de codigo, no pesos; dependencia principal `ssh2`) |

## Arquitectura y entrenamiento

El proyecto se compone de un servidor Node.js (`server.js`) y utiliza una unica dependencia funcional, `ssh2`, para el cliente SFTP. El flujo de despliegue consiste en descomprimir el zip subido, inspeccionar su contenido (eliminar un directorio raiz superfluo, excluir `__pycache__`, `node_modules`, `venv`, `.git` y archivos del sistema), verificar la presencia de `requirements.txt` y de un archivo de arranque reconocido (`main.py`, `bot.py` o `app.py`), leer un `.env` y convertirlo en variables de entorno sin reenviarlo, y finalmente subir el contenido via SFTP al directorio `.fadehost/code`. El proceso de despliegue prueba en orden los endpoints `deploy`, `deployments` y `redeploy` hasta que uno responde con exito.

No existe entrenamiento, fine-tuning, ajuste por retroalimentacion humano (RLHF/DPO) ni cuantizacion, ya que el recurso no es un modelo de aprendizaje automatico. Las restricciones de seguridad declaradas en el codigo son: ningun archivo del zip se ejecuta en el servidor; los tokens de FadeHost se almacenan en el navegador en modo `stateless`, o cifrados con AES-256-GCM en modo servidor (clave en `data/secret.key` con permisos 600); la sesion usa una cookie HttpOnly firmada y el codigo de acceso se protege con `scrypt`. Los limites impuestos en la carga son 5.000 archivos, 250 MB tras descomprimir y 40 MB de zip.

## Capacidades

- Subida de bots de Python empaquetados en zip y despliegue sobre FadeHost via SFTP (puerto 2022, destino `.fadehost/code`).
- Gestion del ciclo de vida: arranque, parada, reinicio, redespliegue y borrado de bots.
- Consulta de logs con soporte de `tail` (`GET /api/bots/{id}/logs?tail=N`).
- Gestion de variables de entorno (`GET`/`PUT /api/bots/{id}/env`).
- Obtencion y configuracion de direccion web publica (`POST /api/bots/{id}/web`).
- Analisis de seguridad del zip: deteccion de rutas no seguras, exclusion de directorios no necesarios, advertencia si se detecta un token de Telegram embebido en el codigo (muestra el nombre del archivo y los ultimos cuatro caracteres).
- Deteccion de `requirements.txt` y del archivo de arranque principal.
- Lectura de `.env` y conversion automatica a variables de entorno.
- No se declara soporte de tool calling ni de razonamiento multi-paso, porque no se trata de un LLM.

## Casos de uso

- Despliegue rapido de bots conversacionales en FadeHost: el usuario sube un zip desde el movil, el sistema lo limpia, lo valida y lo sube via SFTP, evitando la interaccion manual con el panel de control.
- Gestion de variables de entorno en remoto: durante la operacion de un bot en produccion, la aplicacion expone un formulario para modificar claves sin tocar el panel de FadeHost.
- Diagnostico de errores en produccion: el endpoint de logs con `tail` permite ver las ultimas lineas de salida del bot desde un navegador movil, lo que acorta el ciclo de depuracion.
- Automatizacion de actualizaciones: la subida del zip reemplaza el contenido de `.fadehost/code` y relanza el despliegue, valida para actualizar un bot existente sin crear un bot nuevo.
- Revision de higiene de secretos: el analisis del zip advierte si un token de Telegram esta escrito en el codigo, lo que reduce el riesgo de fuga al subir a un repositorio o a un espacio publico.
- Despliegue autoalojado en Hugging Face Spaces o Render: el `Dockerfile` se expone en el puerto 7860 y existe `render.yaml` para la capa gratuita de Render, lo que permite servir la herramienta sin infraestructura propia.
- Integracion en un flujo de CI/CD propio: la API que expone la aplicacion (listado, arranque, parada, logs, variables, borrado) puede invocarse desde scripts para automatizar el ciclo de vida de los bots.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene datos de evaluacion, y no procede comparar metricas de modelos porque no es un modelo de aprendizaje automatico.

## Requisitos de hardware

- No requiere GPU. Se trata de un servidor Node.js ligero con una unica dependencia (`ssh2`).
- Memoria RAM: no disponible; el README solo menciona que la aplicacion se ejecuta con `npm install` y `node server.js` en `http://localhost:3000`.
- CPU: cualquier host con Node.js es suficiente; el coste real lo domina la descompresion y la transferencia del zip (limite 40 MB comprimido / 250 MB descomprimido), no el calculo.
- Opciones de despliegue: Docker (`Dockerfile` escuchando en el puerto 7860), Hugging Face Spaces, Render (capa gratuita con `render.yaml`) o cualquier hosting Node con `npm install --omit=dev && node server.js` y la variable `PORT`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | FadeBot (este repo) | Modelos LLM de la misma cuenta | Alternativas de gestion de bots | Herramientas genericas de despliegue |
|---|---|---|---|---|
| Tipo | Aplicacion web Node.js | No disponibles | No disponibles | No disponibles |
| Parametros | No aplica | No disponible | No disponible | No disponible |
| Contexto | No aplica | No disponible | No disponible | No disponible |
| Rendimiento | No disponible | No disponible | No disponible | No disponible |
| Licencia | No disponible | No disponible | No disponible | No disponible |
| Disponibilidad | Repositorio en Hugging Face (`taha-fadebot/fadebot-code`) | No disponible | No disponible | No disponible |

El autor no ha publicado otros modelos comparables y no se dispone de repositorios equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no hay pesos, tokenizador, ni pipeline declarada. Cualquier evaluacion como modelo de lenguaje no es aplicable.
- La licencia no esta especificada en la informacion disponible; no puede asumirse uso comercial sin confirmacion del autor.
- La API de FadeHost no dispone de un endpoint para subir codigo: la subida se realiza por SFTP con credenciales que el usuario introduce manualmente en el navegador y que quedan almacenadas alli en modo `stateless`. La aplicacion puede ser sensible a fugas si el dispositivo se comparte o se ha comprometido.
- La creacion de un bot nuevo mediante la API requiere un repositorio de GitHub; el README lo advierte explicitamente y propone como alternativa la creacion desde el panel con la opcion "Upload your code".
- La capa gratuita de FadeHost permite un unico bot por cuenta; la capa Starter (3 USD/mes) es necesaria para varios bots. Esto limita el uso en escenarios de pruebas con varios bots en paralelo.
- Se recomienda revisar el `server.js` y las dependencias (`ssh2`) antes de exponer el servicio en internet; el README no documenta un sistema de auditoria de su codigo.
- Riesgo de alucinacion: no aplicable, porque no hay generacion de texto; no obstante, las advertencias de seguridad del analisis del zip se basan en heuristica (deteccion de tokens de Telegram en el codigo) y pueden producir falsos positivos o falsos negativos.
- La documentacion y los mensajes de la aplicacion estan escritos en arabe; la ficha se ofrece en castellano y no traduce los textos originales.

## Enlaces

- Hugging Face: https://huggingface.co/taha-fadebot/fadebot-code
- API de FadeHost (referenciada en el README): https://api.fadehost.com
- SFTP de FadeHost (referenciada en el README): `node.fadehost.net:2022`
- Paquete CLI oficial de FadeHost citado en el README: `npm fadehost@0.1.4`
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
