# ziad-ayman/shop-chat-worker

## Resumen

`ziad-ayman/shop-chat-worker` no es un modelo de pesos abiertos, sino un repositorio de codigo que empaqueta una aplicacion de chat desplegada en Cloudflare Workers. El repositorio contiene un unico fichero `worker.js` con el prompt de sistema, la pagina web de chat y dos endpoints HTTP (`POST /api/chat` y `GET /health`), junto con un `wrangler.toml` que declara el binding de Workers AI.

La inferencia no la ejecuta el autor: se delega en el modelo gestionado de Cloudflare `@cf/qwen/qwen2.5-coder-32b-instruct`, un modelo de 32 mil millones de parametros y 32k tokens de contexto, sin fine-tuning por parte del autor. El asistente esta configurado para responder en arabe egipcio sencillo, devolver codigo seguido de una explicacion breve en arabe e indicar "مش متأكد" (no estoy seguro) en lugar de adivinar.

Su relevancia es documental y practica: sirve como ejemplo minimo de como montar un asistente conversacional con tooling de terceros sobre Workers AI sin gestionar infraestructura, con un plan gratuito limitado a 10.000 Neuronas diarias (equivalentes, segun la propia ficha, a unos 165k tokens de entrada o 110k de salida al dia con la tarifa del modelo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el worker (aplicacion); el modelo subyacente es `@cf/qwen/qwen2.5-coder-32b-instruct`, Qwen2.5 Coder Instruct |
| Parametros totales | 32B (modelo subyacente); el worker no tiene parametros propios |
| Parametros activos | No disponible |
| Longitud de contexto | 32k tokens (modelo subyacente) |
| Tipos de cuantizacion | No disponible (inferencia gestionada por Cloudflare) |
| Idiomas soportados | No disponible en la ficha; el prompt de sistema fuerza respuestas en arabe egipcio |
| Licencia | No disponible en la ficha del repositorio |
| Formato de pesos | No aplica: el repositorio contiene `worker.js` y `wrangler.toml`; no distribuye pesos |

## Arquitectura y entrenamiento

El repositorio no entrena ni ajusta ningun modelo. Es una envoltura (worker) sobre la API de Cloudflare Workers AI: un modulo JavaScript que atiende la pagina de chat y los endpoints `/api/chat` y `/health`, y que reenvia las conversaciones al modelo `@cf/qwen/qwen2.5-coder-32b-instruct` mediante el binding `AI` declarado en `metadata.json` y `wrangler.toml`.

El comportamiento del asistente se controla exclusivamente mediante la cadena `SYSTEM_PROMPT` al principio de `worker.js`: define el idioma de respuesta (arabe egipcio sencillo), el formato (codigo primero, explicacion breve en arabe despues) y una regla de abstenccion explicita ("مش متأكد") frente a preguntas de las que no tenga certeza. No hay datos sobre dataset de entrenamiento, RLHF, DPO ni innovaciones tecnicas propias, porque el autor no realiza ningun entrenamiento.

## Capacidades

- Generacion de texto conversacional en arabe egipcio mediante el prompt de sistema.
- Generacion y explicacion de codigo, con el patron codigo primero y explicacion breve despues.
- Abstenccion controlada por prompt ante informacion incierta (respuesta "مش متأكد").
- Conversaciones multi-turno: el endpoint `/api/chat` acepta un array `messages` con roles `user` y devuelve `{"reply":"..."}`.
- Comprobacion de salud del servicio mediante `GET /health`.
- Personalizacion de la personalidad editando una unica cadena `SYSTEM_PROMPT`.
- Despliegue en dos vias: con `wrangler deploy` o subiendo directamente el script a la API de Cloudflare con un token con permiso Workers Scripts: Edit.
- No se documentan tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de chat de escaparate o tienda: el worker expone una pagina web y un endpoint JSON, por lo que puede incrustarse en una landing para responder dudas de producto en arabe egipcio con el modelo de 32k de contexto.
- Ayuda con codigo para desarrolladores araboparlantes: el prompt de sistema fuerza la salida en formato codigo seguido de explicacion breve, adecuado para consultas rapidas de programacion.
- Prototipo de asistente vertical con personalidad de marca: basta editar `SYSTEM_PROMPT` para cambiar tono, idioma y reglas de abstenccion sin tocar el resto de la aplicacion.
- Integracion backend ligera: `POST /api/chat` con un array `messages` permite conectar un frontend propio o un bot de mensajeria al asistente sin desplegar servidores.
- Monitorizacion de disponibilidad: `GET /health` sirve como sonda para comprobar que el worker responde antes de enrutar trafico.
- Evaluacion de costes en Workers AI: el repositorio sirve para medir el consumo real de Neuronas con el modelo Qwen2.5 Coder 32B y comparar con las 10.000 Neuronas/dia del plan gratuito.
- Despliegue rapido sin CLI: la subida directa por `PUT` a la API de Cloudflare con `metadata.json` permite publicar el asistente desde un script o pipeline con un token de API.
- Base para asistentes multilingues: cambiando el prompt de sistema se puede reorientar el mismo worker a castellano u otro idioma sin cambios de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere GPU local: la inferencia se ejecuta en Cloudflare Workers AI con el modelo `@cf/qwen/qwen2.5-coder-32b-instruct`.
- VRAM estimada para inferencia local: no disponible en la informacion proporcionada; el repositorio no incluye pesos ni cuantizaciones.
- GPU recomendadas: no aplica al worker; para ejecutar el modelo subyacente de 32B en local haria falta hardware de clase A100/H100 o varias GPU consumer de 24 GB con cuantizacion, dato no confirmado en la ficha.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue documentadas: `wrangler deploy` o subida directa por `PUT` a la API de Cloudflare. No se citan vLLM, llama.cpp, Ollama ni TGI porque no hay pesos que servir localmente.
- Limites de servicio: plan gratuito de Workers AI con 10.000 Neuronas/dia, con reinicio a las 00:00 UTC; a la tarifa indicada para el modelo (0,66 USD por millon de tokens de entrada y 1 USD por millon de salida), equivale aproximadamente a 165k tokens de entrada o 110k de salida al dia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | `ziad-ayman/shop-chat-worker` | `@cf/qwen/qwen2.5-coder-32b-instruct` (directo) | Repos/vendorizaciones de ejemplo en Workers AI |
|---|---|---|---|
| Naturaleza | Aplicacion worker con prompt de sistema y UI | Modelo gestionado de proposito general para codigo | Plantillas similares de chat sin modelo propio |
| Parametros | 0 (sin pesos) | 32B | Variable |
| Contexto | 32k heredados del modelo | 32k | No disponible |
| Rendimiento | No disponible | No disponible en la ficha | No disponible |
| Licencia | No disponible | No disponible en la ficha | No disponible |
| Disponibilidad | Publico en Hugging Face, 0 descargas y 0 likes | Via API de Workers AI | Repositorios publicos de ejemplo |

## Limitaciones y advertencias

- El repositorio contiene datos personales del autor en la model card: correo electronico, subdominio `workers.dev` y URL del servicio en produccion.
- No se declara licencia, por lo que no hay permisos explicitos de uso comercial, modificacion ni redistribucion.
- No hay informacion sobre idiomas soportados oficialmente del modelo subyacente; el comportamiento en arabe egipcio depende por completo de la calidad del prompt de sistema.
- El prompt de sistema exige responder "مش متأكد" en caso de duda, pero ello no elimina el riesgo de alucinacion del modelo de 32B.
- La calidad del asistente esta sujeta al modelo Gestionado de terceros: cualquier cambio de version o retirada del modelo `@cf/qwen/qwen2.5-coder-32b-instruct` en Workers AI afecta al servicio sin control del autor.
- Ligado a Cloudflare: requiere cuenta, binding `AI` y token con Workers Scripts: Edit; no es portable a otros proveedores sin reescribir la llamada de inferencia.
- El plan gratuito se agota en 10.000 Neuronas/dia; en produccion habria que presupuestar el consumo o pasar a plan de pago.
- No hay tests, versionado de la aplicacion ni politicas de moderacion o filtrado de contenido documentadas.
- Al ser un asistente de cara al publico con datos identificativos expuestos, conviene revisar la configuracion antes de reutilizar el codigo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ziad-ayman/shop-chat-worker
- Pagina en vivo: https://shop-chat.zayedaymn96.workers.dev
- Endpoint de chat: https://shop-chat.zayedaymn96.workers.dev/api/chat
- Endpoint de salud: https://shop-chat.zayedaymn96.workers.dev/health
- Workers AI de Cloudflare (servicio utilizado): https://developers.cloudflare.com/workers-ai/
- API de scripts de Cloudflare Workers: https://api.cloudflare.com/client/v4/accounts/
