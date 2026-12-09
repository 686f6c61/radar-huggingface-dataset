# skyport-demo/skyport-app

## Resumen

SkyPort no es un modelo de inteligencia artificial, sino una aplicacion web completa de reserva de vuelos publicada en Hugging Face bajo el identificador `skyport-demo/skyport-app`. El repositorio contiene un backend desarrollado con FastAPI y SQLite, junto con una interfaz web de una sola pagina (SPA) escrita en HTML, CSS y JavaScript sin dependencias externas. El proyecto se presenta como trabajo de la asignatura Software Engineering e implementa busqueda de vuelos, reserva de asientos, pago simulado, cancelacion y reembolso.

La relevancia de esta ficha es limitada en el contexto de evaluacion de modelos: no hay pesos, no hay arquitectura neuronal, no hay tokenizador ni datos de entrenamiento. El autor lo despliega como una aplicacion Docker (SDK `docker`, puerto 7860) en Hugging Face Spaces, no como un modelo alojado. Por tanto, la mayoria de los campos tecnicos habituales (parametros, contexto, cuantizacion, licencia) no estan disponibles o no aplican.

Se documenta aqui con rigor para que desarrolladores e investigadores no confundan este repositorio con un modelo de lenguaje y puedan evaluar rapidamente que es, que ofrece y que limitaciones tiene como artefacto de software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion web: backend FastAPI + SQLite, frontend SPA en HTML/CSS/JS sin frameworks |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible como modelo; la documentacion esta en arabe y el codigo en ingles |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos; el artefacto es codigo fuente Python/JS y una base de datos SQLite) |

## Arquitectura y entrenamiento

No existe entrenamiento ni arquitectura de red neuronal. El sistema se compone de un backend FastAPI con rutas HTTP, una capa de servicios con la logica de negocio (precios, reserva de asientos, pago, reembolso), una capa de acceso a datos sobre SQLite con esquema y datos semilla, esquemas Pydantic para validacion de peticiones y respuestas, y utilidades de seguridad para hash de contrasenas y gestion de tokens. El frontend es una SPA con enrutado por hash que consume la API.

La persistencia se realiza en `skyport.db`, creada automaticamente en el primer arranque con datos de ejemplo: 8 aeropuertos, 2 aviones y 200 vuelos distribuidos en 10 dias. La concurrencia en la reserva de asientos se gestiona con transacciones `BEGIN IMMEDIATE` para evitar doble reserva, devolviendo HTTP 409 en caso de conflicto. El pago es una simulacion interna: cualquier tarjeta terminada en `0000` se rechaza con codigo 402 y el resto se acepta generando una referencia de transaccion. No hay integracion con pasarelas de pago, servicios de correo ni sistemas de ticketing externos.

## Capacidades

- Busqueda de vuelos por origen, destino, fecha y clase de asiento.
- Consulta de detalle de vuelo con precios por clase (Economy, Business, First).
- Mapa de asientos disponibles y seleccion de asiento.
- Reserva con bloqueo temporal de 15 minutos (`PENDING`) y liberacion automatica si no se paga.
- Pago simulado con generacion de referencia de transaccion.
- Cancelacion con calculo de reembolso escalonado (90 %, 50 % o 0 % segun antelacion).
- Autenticacion de usuarios con registro, login y token de sesion almacenado en tabla `sessions`.
- Panel de administracion: listado de reservas, gestion de reembolsos, aprobacion de reembolsos, informe de ventas y alta de vuelos.
- Interfaz web completa con pantallas de inicio, resultados, detalle, pago, confirmacion, billete electronico y "mis reservas".
- Script de prueba end-to-end (`scripts/smoke_test.py`) para validar el flujo completo de la API.

## Casos de uso

- Docencia de ingenieria del software: el repositorio sirve como ejemplo funcional de arquitectura en capas (rutas, servicios, persistencia) con pruebas de humo, util para asignaturas que ensenan diseno de APIs REST y separacion de responsabilidades.
- Prototipo de sistema de reservas: un equipo puede clonar el proyecto y sustituir SQLite por PostgreSQL y la simulacion de pago por una pasarela real para obtener una base de partida de un motor de reservas.
- Demostracion de concurrencia en reservas: el uso de `BEGIN IMMEDIATE` y la respuesta 409 ante conflicto constituye un caso practico para explicar control de concurrencia optimista y pesimista en bases de datos relacionales.
- Evaluacion de FastAPI y Pydantic: el proyecto ilustra el uso de dependencias de autenticacion, esquemas de validacion y documentacion automatica con Swagger en `/docs`.
- Pruebas de integracion y CI/CD: el script `smoke_test.py` puede integrarse en un pipeline para verificar que los endpoints principales responden tras cada cambio.
- Referencia para interfaces SPA sin dependencias: el frontend en HTML/CSS/JS crudo con enrutado por hash y graficos SVG puede servir de plantilla para proyectos que quieran evitar frameworks de frontend.
- Simulacion de flujos de negocio con reglas de precio y reembolso: util para validar logica de tarificacion (multiplicadores por clase, impuestos, cargos) antes de portarla a un sistema productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al no ser un modelo neuronal, no requiere GPU ni VRAM para inferencia.
- Ejecucion local con Python 3 y las dependencias de `requirements.txt` (FastAPI, Uvicorn, Pydantic, entre otras); el consumo de memoria es minimo y cabe en cualquier equipo de desarrollo.
- Despliegue como contenedor Docker en Hugging Face Spaces (SDK `docker`, puerto 7860) o en cualquier plataforma que soporte contenedores.
- Base de datos SQLite embebida; no requiere servidor de base de datos independiente.
- Latencia y throughput no disponibles; dependen del hardware de despliegue y del volumen de peticiones.
- No cabe en GPU consumer ni es aplicable; la pregunta de "cabe en consumer GPU" no tiene sentido para este artefacto.

## Comparativa con modelos similares

| Proyecto | Tipo | Stack | Persistencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkyPort (`skyport-demo/skyport-app`) | Aplicacion web de reservas | FastAPI + SQLite + SPA vanilla | SQLite embebida | no disponible | Hugging Face Spaces (Docker) |
| Alternativa tipica: proyecto de reservas con Django | Aplicacion web | Django + PostgreSQL | PostgreSQL | variable (MIT, GPL, etc.) | GitHub, PyPI |
| Alternativa tipica: API de reservas con Express y MongoDB | Aplicacion web | Node.js + Express + MongoDB | MongoDB | variable | GitHub, npm |

No se dispone de informacion sobre proyectos comparables directos en Hugging Face con el mismo alcance; la comparativa anterior es generica y no se basa en datos publicados del autor.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no procesa lenguaje natural ni soporta tool calling en el sentido de un LLM.
- Licencia no declarada: no se puede asumir permiso para uso comercial sin consultar al autor.
- Seguridad de produccion insuficiente: los tokens se guardan en tabla `sessions` sin expiracion declarada; el README reconoce que en produccion deberia usarse JWT con caducidad.
- Uso de `float` para importes monetarios, con el consiguiente riesgo de errores de redondeo; el propio autor indica que en produccion deberia usarse `Decimal`.
- Pago, billetes y notificaciones son simulaciones internas; no hay integracion real con pasarelas ni sistemas de emision.
- Credenciales de ejemplo publicadas en el README (`admin@skyport.com` / `Admin@123`, `kareem@skyport.com` / `Test@12345`): deben rotarse o eliminarse antes de cualquier despliegue accesible publicamente.
- Base de datos SQLite con datos semilla; no apta para cargas concurrentes altas sin migracion a un motor cliente-servidor.
- Documentacion en arabe y codigo en ingles; no hay traduccion al castellano ni guia de contribucion.
- Riesgo de alucinacion no aplica; el riesgo relevante es de seguridad y de integridad de datos si se reutiliza el codigo sin auditoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/skyport-demo/skyport-app
- Documentacion interactiva (Swagger) del despliegue: no disponible como URL publica en la informacion proporcionada
- Interfaz web del despliegue: no disponible como URL publica en la informacion proporcionada
- Paper, blog o repositorio adicional: no disponible
