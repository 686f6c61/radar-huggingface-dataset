# taifalhilm/hermes-bot

## Resumen

`taifalhilm/hermes-bot` no es un modelo de lenguaje, sino un repositorio de despliegue publicado en Hugging Face que empaqueta un bot de Telegram basado en el agente Hermes. El contenido real del repositorio es una imagen Docker construida sobre `python:3.11-slim` que instala el paquete `hermes-agent==0.19.0` y ejecuta el gateway de Hermes en modo long polling contra la API de Telegram. El autor lo publica con el objetivo de poder alojarlo en un proveedor de hosting gratuito (Render, en su blueprint `render.yaml`) manteniéndolo activo mediante un endpoint de salud en `/`.

La relevancia de esta ficha es limitada desde el punto de vista de evaluación de modelos: no hay pesos, no hay arquitectura de red neuronal descrita, no hay tokenizador ni dataset. El modelo subyacente que responde a las peticiones es un modelo gratuito enrutado a través de OpenRouter, cuya identidad concreta no se especifica en la model card. Por tanto, esta ficha documenta el artefacto de despliegue con la información disponible y marca explícitamente como "no disponible" todo lo que no se puede verificar.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, fue creado el 2026-12-13 y actualizado minutos después, y no declara licencia ni idiomas. Es, en la práctica, un proyecto personal de integración agente-mensajería más que un modelo publicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de ML; es una imagen Docker (`python:3.11-slim`) que ejecuta `hermes-agent==0.19.0` como gateway de Telegram |
| Parametros totales | no disponible (no se publican pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo enrutado por OpenRouter, no especificado) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de despliegue; contiene `Dockerfile`, `app.py`, `config.yaml`, `render.yaml`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento que describir: el repositorio no contiene pesos ni código de modelado. El componente técnico es un contenedor Docker que sirve un endpoint `GET /` devolviendo `200 ok` en la variable `$PORT` y supervisa el proceso `hermes gateway run`, que mantiene una conexión de long polling con la API de Telegram. La configuración (`config.yaml`) fija el proveedor OpenRouter y un modelo gratuito cuyo identificador exacto no se detalla en la model card.

El flujo de inferencia depende por completo de OpenRouter: las peticiones del bot se reenvían al modelo remoto seleccionado en la configuración, de modo que cualquier capacidad, contexto o comportamiento del sistema final viene determinado por ese modelo externo y no por el repositorio. La innovación técnica del artefacto es de infraestructura, no de modelado: el uso de un health check para evitar que el hosting gratuito apague el servicio inactivo, complementado con un pinger externo cada 10 minutos para mantener vivo el long polling.

## Capacidades

- Recepción y respuesta de mensajes de Telegram mediante long polling, sin necesidad de webhook público.
- Ejecución de un agente conversacional (Hermes) con las capacidades que aporte el modelo enrutado por OpenRouter, no especificadas.
- Control de acceso por lista de usuarios permitidos (`TELEGRAM_ALLOWED_USERS`, con el ID `138992263` como valor por defecto).
- Canal de inicio configurable (`TELEGRAM_HOME_CHANNEL`).
- Endpoint de salud HTTP (`GET /` → `200 ok`) para integración con balanceadores y plataformas de hosting.
- Despliegue reproducible mediante blueprint de Render (`render.yaml`).
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo thinking propias del repositorio.

## Casos de uso

- Asistente personal en Telegram: el bot puede desplegarse en un hosting gratuito y responder a un único usuario autorizado, usando el modelo gratuito de OpenRouter como motor de respuesta.
- Prototipado rápido de agentes conversacionales: sirve como plantilla Docker mínima para validar la integración entre `hermes-agent`, OpenRouter y Telegram antes de invertir en infraestructura propia.
- Automatización de tareas personales vía chat: al estar basado en un agente, puede canalizar comandos o consultas del usuario a través de la conversación de Telegram.
- Demostración de despliegue con health check: el patrón `app.py` + `render.yaml` es reutilizable para cualquier servicio que necesite mantenerse despierto en planes gratuitos.
- Entorno de pruebas de bajo coste: permite experimentar con el SDK `hermes-agent` sin coste de GPU, delegando la inferencia a un proveedor externo.
- Base para bots de un solo canal: la configuración por variables de entorno facilita replicar el despliegue en otros hosts compatibles con Docker.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye pesos ni evaluaciones, y el modelo subyacente enrutado por OpenRouter no se identifica, por lo que no es posible atribuir métricas de MMLU, HumanEval, GSM8K ni similares a este artefacto.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se delega a OpenRouter y el contenedor solo ejecuta el cliente del gateway.
- CPU y RAM: suficientes para `python:3.11-slim` y el proceso `hermes-agent`; el plan gratuito de Render es el objetivo declarado.
- GPU recomendadas: ninguna; no se requiere acelerador local.
- Cabe en cualquier host que ejecute Docker, incluidos planes gratuitos con suspensión por inactividad.
- Opciones de despliegue: Docker, Render (blueprint incluido), cualquier plataforma compatible con contenedores y variables de entorno.
- Latencia y throughput: no disponibles; dependen del proveedor OpenRouter y del modelo gratuito seleccionado, no del repositorio.
- Requiere un pinger externo cada 10 minutos para evitar la suspensión del servicio en hosts gratuitos.

## Comparativa con modelos similares

No disponible. No se conocen alternativas directamente comparables porque el repositorio no es un modelo de lenguaje sino un artefacto de despliegue de un agente sobre Telegram; la comparación relevante sería con otras plantillas de bot (por ejemplo, integraciones de BotFather con frameworks de agentes), pero no se dispone de datos verificables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni arquitectura; no debe evaluarse como LLM.
- El modelo real que responde es un modelo gratuito de OpenRouter no identificado, con calidad, contexto y límites desconocidos.
- Sin licencia declarada: no se puede asumir permiso para uso comercial ni redistribución.
- Dependencia crítica de dos secretos (`OPENROUTER_API_KEY` y `TELEGRAM_BOT_TOKEN`) que deben gestionarse en el panel del host; una filtración compromete el bot y la cuenta del proveedor.
- El ID de usuario `138992263` aparece como valor por defecto en la model card; conviene revisarlo antes de desplegar para no exponer el bot a un tercero.
- Los hosts gratuitos suspenden servicios inactivos; sin pinger externo, el long polling se interrumpe y el bot deja de responder.
- No hay garantías de disponibilidad, soporte ni mantenimiento; 0 descargas y 0 likes indican un proyecto sin validación comunitaria.
- Riesgo de alucinación y sesgos heredado íntegramente del modelo enrutado por OpenRouter, no documentado en este repositorio.
- El uso de long polling puede verse limitado por la política de la API de Telegram y por los timeouts del host.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/taifalhilm/hermes-bot
- Paquete `hermes-agent` (referenciado en el Dockerfile): no disponible como enlace verificado en la información proporcionada
- OpenRouter: no disponible como enlace verificado en la información proporcionada
- Render (plataforma de despliegue mencionada): no disponible como enlace verificado en la información proporcionada
