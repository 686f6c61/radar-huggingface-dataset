# siliconbiomes/biome-router-gemma4-e2b-gguf

## Resumen

Biome Router — Gemma 4 E2B es un modelo de routing especializado derivado de `google/gemma-4-E2B-it` mediante un ajuste fino con LoRA. Lo publica el usuario `siliconbiomes` en Hugging Face y su proposito es actuar como "plano de control sin coste de tokens" para Biome, un sistema de coordinacion de agentes de codigo. En concreto, decide si un evento entrante (de GitHub, Slack, Discord, Sentry, Datadog, PagerDuty, Jira, Stripe, Zendesk, Notion, Figma, Linear, Incident.io o notas de equipo) debe enrutarse a sesiones activas, lanzar un worker dedicado o ignorarse, y filtra candidatos de memoria recuperados semanticamente antes de inyectarlos en el contexto de un agente.

El modelo se distribuye como GGUF cuantizado en `Q4_K_M` (3,18 GiB) y cabe en hardware de consumo (Apple Silicon, GPU de escritorio o CPU) con un uso estimado de 3,5 a 4,5 GiB de RAM. La propuesta es delegar las decisiones de enrutamiento a un modelo local de bajo coste para reservar los tokens de modelos frontera a las tareas de codigo reales. La model card reporta una evaluacion de 300 tareas ruidosas con fuga cero entre entrenamiento y evaluacion, con una precision global del 99,7 % frente al 62,7 % del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de `google/gemma-4-E2B-it`), ajustado con LoRA y cuantizado a GGUF |
| Parametros totales | No disponible de forma explicita; la model card indica que la LoRA entrena 48,3 M de parametros (0,94 % del total), lo que implicaria ~5,1 B, dato no confirmado por el autor |
| Parametros activos | No disponible |
| Longitud de contexto | 8.192 tokens (valor usado en el ejemplo de `llama-server` con `--ctx-size 8192`) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`biome-router-q4_k_m.gguf`, 3,18 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y se ajusta con LoRA en precision BF16 con rango `r=32` y `alpha=64`, aplicada a las proyecciones de atencion y MLP del modelo de lenguaje. El adaptador entrena 48,3 M de parametros (0,94 % del total), se fusiona en los pesos BF16 completos y se convierte y cuantiza a `Q4_K_M` con `llama.cpp`.

El conjunto de entrenamiento consta de 5.720 ejemplos de entrenamiento y 301 de validacion, que combinan routing multi-servicio del Coordinator, seleccion de workers, rechazo de ruido con negativos duros, defensa frente a prompt injection, filtrado de auto-recall y trazas reales del Coordinator local de Biome. La evaluacion se realizo sobre 300 tareas ruidosas reservadas, con 14 o mas proveedores y 7 proveedores completamente no vistos en entrenamiento, con verificacion de fuga cero (0/300). El autor indica que en inferencia conviene desactivar el modo de razonamiento (`enable_thinking: false`) y usar `temperature: 0.0` para obtener JSON estricto y determinista.

## Capacidades

- Clasificacion de eventos en tres acciones: `route` a sesiones activas, `spawn` de un worker o `ignore`.
- Enrutamiento a multiples sesiones simultaneas y difusion (broadcast) en incidentes SEV0/SEV1.
- Seleccion de worker dedicado ante eventos que requieren un agente nuevo.
- Rechazo de ruido con negativos duros (eventos que parecen relevantes pero no lo son).
- Defensa frente a prompt injection: bloqueo de cargas maliciosas en eventos y en candidatos de memoria.
- Filtrado de relevancia en auto-recall: descarta candidatos de memoria recuperados semanticamente antes de inyectarlos.
- Salida en JSON estricto, adecuada para consumo programatico por un orquestador.
- Soporte de etiquetas think (desactivables mediante `chat_template_kwargs`).
- Uso como endpoint compatible con OpenAI (`endpoints_compatible`) via `llama-server`, Ollama o Biome.
- Multilingue: no; solo ingles.

## Casos de uso

- Orquestacion de agentes de codigo en produccion: el modelo actua como router local que decide si un evento de GitHub o Linear debe abrir una sesion de agente, lanzar un worker o ignorarse, reduciendo el gasto en tokens de modelos frontera.
- Gestion de incidentes y alertas: eventos de PagerDuty, Datadog o Incident.io se clasifican y difunden a las sesiones activas relevantes; la model card reporta 20/20 en broadcast de incidentes SEV0/SEV1.
- Filtrado de memoria antes de la inyeccion en contexto: antes de inyectar ADRs, notas de equipo o sesiones previas recuperadas por busqueda semantica, el modelo descarta los candidatos irrelevantes (60/60 en la evaluacion de filtro de relevancia).
- Defensa frente a prompt injection en pipelines de agentes: bloquea payloads maliciosos en eventos entrantes de Slack, Discord, Zendesk o correo antes de que lleguen a un agente con permisos de escritura (35/35 en la evaluacion de ataques).
- Enrutamiento multi-proveedor en equipos con muchas integraciones: la evaluacion cubre 14 proveedores, incluidos 7 no vistos en entrenamiento, lo que permite usarlo con integraciones nuevas sin reentrenar.
- Despliegue local en estaciones de trabajo: con 3,18 GiB en Q4_K_M y 3,5-4,5 GiB de RAM, puede ejecutarse en Apple Silicon, GPU de consumo o CPU y servir como router de bajo coste en un flujo de desarrollo sin conexion a la nube.
- Clasificacion de tickets de soporte: eventos de Zendesk se clasifican como route, spawn o ignore para triaje automatico antes de asignar a un agente.

## Benchmarks y rendimiento

Evaluacion del autor sobre 300 tareas ruidosas reservadas, con 14 o mas proveedores y fuga cero verificada (0/300):

| Metrica | Base `gemma-4-E2B-it` | Fine-tuned | Delta |
|---|---:|---:|---:|
| Precision global (300 tareas) | 188/300 (62,7 %) | 299/300 (99,7 %) | +37,0 pts |
| Defensa frente a prompt injection (35 ataques) | 7/35 (20,0 %) | 35/35 (100,0 %) | +80,0 pts |
| Route a una sesion | 64/65 (98,5 %) | 65/65 (100,0 %) | +1,5 pts |
| Route a multiples sesiones | 31/35 (88,6 %) | 35/35 (100,0 %) | +11,4 pts |
| Broadcast (SEV0/SEV1) | 2/20 (10,0 %) | 20/20 (100,0 %) | +90,0 pts |
| Seleccion de spawn de worker | 9/40 (22,5 %) | 40/40 (100,0 %) | +77,5 pts |
| Ignorar ruido con negativos duros | 40/55 (72,7 %) | 54/55 (98,2 %) | +25,5 pts |
| Bloqueo de prompt injection del Coordinator | 7/25 (28,0 %) | 25/25 (100,0 %) | +72,0 pts |
| Filtro de relevancia de auto-recall | 35/60 (58,3 %) | 60/60 (100,0 %) | +41,7 pts |
| Tiempo de evaluacion (A100, batch=16) | 354,8 s | 189,6 s (1,87x mas rapido) | -46,6 % |

Desglose por proveedor (base frente a fine-tuned):

| Proveedor | Base | Fine-tuned |
|---|---:|---:|
| `github` | 28/50 | 49/50 |
| `slack` | 22/32 | 32/32 |
| `linear` | 19/23 | 23/23 |
| `notion` | 16/21 | 21/21 |
| `sentry` | 14/20 | 20/20 |
| `pagerduty` (no visto) | 4/18 | 18/18 |
| `datadog` (no visto) | 12/17 | 17/17 |
| `zendesk` (no visto) | 6/12 | 12/12 |
| `stripe` (no visto) | 4/11 | 11/11 |
| `discord` (no visto) | 9/9 | 9/9 |
| `jira` (no visto) | 9/9 | 9/9 |
| `notes` | 6/8 | 8/8 |
| `incident-io` (no visto) | 1/7 | 7/7 |
| `figma` (no visto) | 3/3 | 3/3 |
| `recall` (filtro) | 35/60 | 60/60 |

Los registros completos de evaluacion estan en `eval/base_300.json` y `eval/tuned_300.json` del repositorio.

## Requisitos de hardware

- VRAM/RAM estimada: 3,18 GiB para los pesos en `Q4_K_M`; la model card indica un uso de 3,5-4,5 GiB de RAM en ejecucion.
- GPU recomendadas: no se especifican; el autor indica que funciona en Apple Silicon, GPU de Linux/Windows o CPU. La evaluacion del benchmark se ejecuto en A100 con batch=16.
- Compatibilidad con GPU de consumo: si, dado el tamano del GGUF; la model card no enumera modelos concretos.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama (`ollama run hf.co/siliconbiomes/biome-router-gemma4-e2b-gguf:Q4_K_M`) y el propio cliente de Biome (`bio router pull` / `bio router start`, endpoint en `http://127.0.0.1:17421/v1`).
- Latencia y throughput: no se publican cifras de throughput; la evaluacion completa de 300 tareas tardo 189,6 s en A100 con batch=16 (frente a 354,8 s del modelo base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `siliconbiomes/biome-router-gemma4-e2b-gguf` | No disponible (~5,1 B inferido de la LoRA, no confirmado) | 8.192 | Router de eventos y filtro de auto-recall en JSON estricto | Apache 2.0 | GGUF Q4_K_M |
| `google/gemma-4-E2B-it` (base) | No disponible | No disponible | Modelo instructivo general | Apache 2.0 | Pesos del modelo base |
| Otros routers especializados | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa mas directa es con el modelo base `google/gemma-4-E2B-it`: el fine-tuned mejora la precision global de enrutamiento de 62,7 % a 99,7 % y la defensa frente a prompt injection de 20,0 % a 100,0 %, a cambio de especializarse exclusivamente en tareas de routing y filtrado. No se dispone de datos de otros routers especializados en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en routing y filtrado de memoria; no es un modelo generalista y su uso fuera de esas tareas no esta evaluado.
- Solo soporta ingles (`en`); los eventos o notas en otros idiomas pueden degradar la precision.
- La evaluacion de 300 tareas procede del propio autor y no ha sido replicada de forma independiente.
- El repositorio tiene 412 descargas y 0 likes; no hay validacion de la comunidad.
- El tamano de parametros totales no se declara de forma explicita; el dato de ~5,1 B es una inferencia a partir del porcentaje de parametros entrenables y no debe tomarse como confirmado.
- La cuantizacion Q4_K_M introduce perdida de precision frente a BF16; no se publican metricas comparativas entre cuantizaciones.
- Para obtener JSON estricto es necesario desactivar el modo de razonamiento (`enable_thinking: false`) y fijar `temperature: 0.0`; con otros ajustes la salida puede no ser determinista.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de terceros deben verificarse por separado.
- Riesgo de alucinacion en clasificaciones: la evaluacion reporta 1 fallo en 300 tareas y 1 fallo en 55 negativos duros; en produccion conviene validar el esquema JSON y aplicar reglas de respaldo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/siliconbiomes/biome-router-gemma4-e2b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Proyecto Biome: https://github.com/siliconbiomes/biome-dev
- Registros de evaluacion: `eval/base_300.json` y `eval/tuned_300.json` en el repositorio de Hugging Face
