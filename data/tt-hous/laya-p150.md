# tt-hous/laya-p150

## Resumen

Laya es un modelo de decisión calibrada de 421 millones de parámetros desarrollado por Convai Innovations, publicado originalmente como `convaiinnovations/laya` y empaquetado aquí por `tt-hous` para su ejecución sobre aceleradores Tenstorrent Blackhole p150 y p150x4. No es un modelo de lenguaje generativo: se trata de un encoder ModernBERT-large (28 capas, dimensión oculta 1024, activación GeGLU, RoPE de doble theta y una capa de atención global por cada tres) rematado por una cabeza de decisión de 2 capas con un scorer de marcadores de opción y una cabeza de acto, entrenado con aprendizaje por refuerzo contra reglas de scoring propias (proper scoring rules). El modelo responde en una única pasada hacia delante a preguntas tipadas de tipo `noul`, `choice` y `score` sobre un estado textual o JSON, devolviendo probabilidades calibradas, y nunca genera texto libre.

Este paquete concreto no distribuye pesos nuevos: sirve el checkpoint raíz en inglés de `convaiinnovations/laya` (revisión `7b928d82`) a través de la API `/v1/systemone` del servidor `laya-serve` de los autores, con una página de demostración en `/demo/`. Su relevancia actual reside en que demuestra el despliegue de un modelo de decisión no generativo sobre hardware Tenstorrent, con perfiles de servicio específicos para un chip p150 y para un mesh 1x4 p150x4 en paralelismo de datos, y con métricas de paridad frente a la referencia en CPU fp32 del mismo checkpoint.

La ventana de contexto efectiva es de 512 tokens para el estado (`max_len`) y de 192 tokens para la cabeza de decisión (`head_max_len`), lo que lo sitúa en la categoría de clasificadores y enrutadores de texto corto más que en la de modelos conversacionales. La licencia es Apache 2.0 y el repositorio ocupa 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT-large (28 capas, hidden 1024, GeGLU, RoPE de doble theta, una capa de atencion global por cada tres) con cabeza de decision de 2 capas (scorer de marcadores de opcion + act head) |
| Parametros totales | 421 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens para el estado (`max_len`); 192 tokens para la cabeza de decision (`head_max_len`) |
| Tipos de cuantizacion | no disponible como opcion de usuario; el perfil `p150` usa bfp8 en pesos, bf16 en activaciones, HiFi3 y erf GELU exacto |
| Idiomas soportados | ingles (checkpoint raiz en ingles); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos originales del checkpoint `convaiinnovations/laya` descargados desde el Hub; empaquetado como contenedor Docker con manifiesto de `tt-model-manager` 0.1.0 (esquema 5.1); no se distribuyen GGUF ni safetensors propios en este repo |

## Arquitectura y entrenamiento

El backbone es ModernBERT-large, un encoder transformer con 28 capas, dimensión oculta de 1024, activación GeGLU, RoPE con doble theta y un patrón de atención que intercala una capa de atención global por cada tres capas locales. Sobre ese encoder, Convai Innovations añade una cabeza de decisión de dos capas compuesta por un scorer de marcadores de opción y una cabeza de acto. El entrenamiento se realizó con aprendizaje por refuerzo contra reglas de scoring propias (proper scoring rules), lo que explica que la salida sea una distribución de probabilidad calibrada y no una secuencia de tokens.

El paquete de Tenstorrent no reentrena ni modifica los pesos: los descarga en la revisión `7b928d828b7b0e022f929d9bd2e44165aa270148` y los sirve con un backend propio. La innovación técnica destacable está en el lado del despliegue: el perfil `p150` captura 30 trazas (combinaciones de filas 1, 2, 4, 5, 8, 10, 16, 32, 50, 64 por longitudes de 128, 256 y 512 tokens, 141,5 MiB en total) antes de declararse listo, y el perfil `p150x4` reparte las filas en paralelo de datos sobre un mesh 1x4 sin fabric. El servidor expone tiempos por petición en las cabeceras `X-Inference-Time-Ms`, `X-Laya-Device-Ms` y `X-Laya-Batch`.

## Capacidades

- Decisión tipada calibrada sobre texto o estado JSON: preguntas de tipo `noul` (sí/no), `choice` (elección entre opciones) y `score` (puntuación), con probabilidades calibradas en una sola pasada.
- Clasificación de texto: etiquetado de categorías (por ejemplo, 4 etiquetas de AG News o 6 emociones de DAIR Emotion) con probabilidades por clase.
- Enrutamiento y triaje: selección entre opciones predefinidas con margen de confianza configurable (`min_confidence`).
- Guardrails y relevancia: evaluación de si un texto cumple criterios dados mediante preguntas `noul`.
- Procesamiento por lotes: endpoint `/v1/systemone/batch` con 1 a 64 estados que comparten un mismo conjunto de preguntas.
- Integración con agentes: el shim `shim/laya_tt_backend.py` instala un `TtBackend` en un agente `laya` de pip que redirige `agent.model.forward` al endpoint `/v1/forward` del servidor.
- No genera texto libre, no soporta tool calling en el sentido de los LLM, no tiene visión, audio ni modo de razonamiento extendido.
- Multilingüismo: limitado al inglés del checkpoint raíz.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia, formular una pregunta `choice` con las colas disponibles y usar la probabilidad calibrada para asignar automáticamente, derivando a revisión humana cuando la confianza cae por debajo de `min_confidence`.
- Triaje de moderación y guardrails: preguntas `noul` sobre criterios explícitos (por ejemplo, si un mensaje contiene una petición de datos personales) para bloquear o escalar contenido antes de que llegue a un LLM generativo.
- Puntuación de relevancia en búsqueda: preguntas `score` para ordenar candidatos recuperados por un motor de búsqueda, aprovechando el bajo coste por decisión (13,2 ms por pregunta en p150x4 y hasta 940 preguntas por segundo en lote).
- Clasificación de noticias y sentimiento: uso directo como clasificador de 4 etiquetas sobre titulares (0,955 de accuracy en AG News en este paquete) o de 6 emociones (0,593 en DAIR Emotion) en pipelines de analítica de contenido.
- Filtrado previo en pipelines RAG: decidir con una pregunta `noul` si un fragmento recuperado responde a la consulta del usuario antes de invocar un modelo generativo, reduciendo coste y alucinaciones aguas abajo.
- Evaluación automática de respuestas: puntuar con preguntas `score` la calidad de una respuesta candidata frente a criterios definidos, con probabilidades calibradas que permiten fijar umbrales de aceptación.
- Decisión sobre estado JSON estructurado: el endpoint acepta un estado JSON además de texto, lo que permite condicionar decisiones de negocio (por ejemplo, aprobar o rechazar una operación) sobre el estado serializado de un sistema.

## Benchmarks y rendimiento

Evaluaciones zero-shot de este paquete sobre un p150, frente a las cifras de referencia de la model card de `convaiinnovations/laya`:

| Evaluacion | Este paquete | Referencia | Items |
|---|---:|---:|---|
| LocalLLaMA/typed-decisions, accuracy zero-shot | 0,359 | 0,362 | 400 casos, 2.000 decisiones |
| typed-decisions, soft accuracy | 0,332 | 0,332 | 2.000 decisiones |
| typed-decisions, Brier | 0,311 | 0,316 | 2.000 decisiones |
| typed-decisions, ECE | 0,172 | 0,175 | 2.000 decisiones |
| typed-decisions, score MAE | 0,689 | 0,694 | 2.000 decisiones |
| AG News (4 etiquetas), accuracy | 0,955 | 0,950 | 400 decisiones |
| DAIR Emotion (6 etiquetas), accuracy | 0,593 | 0,595 | 400 decisiones |

Paridad frente a la referencia CPU fp32 del mismo checkpoint:

| Metrica de paridad | Este paquete | Items |
|---|---:|---|
| typed-decisions accuracy / soft accuracy / Brier / ECE / score MAE | 0,3615 / 0,3315 / 0,3155 / 0,1747 / 0,6937 | 2.000 decisiones |
| Decisiones con confianza (margen de referencia al menos 0,10) que coinciden | 403 de 403 | 488 decisiones (rutas wire y tensor) |
| Coincidencia de argmax | 476 de 488 | 488 decisiones |
| Delta absoluto maximo de p, mediana / p95 / maximo | 0,008 / 0,031 / 0,12 | 488 decisiones |
| PCC del logit del scorer | 0,994 | 488 decisiones |
| Decisiones con confianza que coinciden, suites de una fila | 777 de 779 | 800 decisiones (AG News 400, DAIR Emotion 400); mediana delta 0,001, maximo 0,27 |
| Paridad smoke en p150x4 | 97 de 100 decisiones, 82 de 82 con confianza | 10 |

Rendimiento medido del perfil `p150x4` (build 5, imagen empaquetada): 13,2 / 16,1 / 22,3 / 68,5 ms para 1 / 5 / 10 / 50 preguntas, y de 349 a 940 preguntas por segundo en lote. Una sola pregunta es más lenta que en un solo chip (13,2 frente a 10,9 ms) por el sobrecoste del host del mesh.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole p150 (un chip) o p150x4 (mesh 1x4). No está pensado para GPU convencionales ni para CPU en producción.
- VRAM estimada: no aplica; el modelo se ejecuta sobre memoria del dispositivo Tenstorrent. El repositorio ocupa 0,9 GB y las trazas capturadas en el perfil `p150` suman 141,5 MiB.
- GPU recomendadas: no disponibles; el paquete no soporta CUDA.
- Cabe en GPU de consumo: no disponible; el despliegue documentado requiere hardware Tenstorrent.
- Opciones de despliegue: CLI `tt` (`uv tool install tenstorrent`) con `tt serve tt-hous/laya`, o `tt-model serve tt-hous/laya` sin la CLI. El servidor HTTP propio escucha en el puerto 20000 o en el siguiente libre. Requiere Docker. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,2 ms por pregunta individual en p150x4 y hasta 940 preguntas por segundo en lote; 10,9 ms por pregunta en p150. El primer arranque compila kernels para el dispositivo y tarda varios minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tt-hous/laya-p150 (este paquete) | 421 M | 512 tokens de estado, 192 de cabeza | Decision tipada calibrada, clasificacion | Apache 2.0 | Tenstorrent p150 / p150x4 |
| convaiinnovations/laya | 421 M | 512 tokens de estado, 192 de cabeza | Decision tipada calibrada, clasificacion | no disponible en la informacion proporcionada | Hugging Face, checkpoint original |
| answerdotai/ModernBERT-large | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Encoder de texto (base del anterior) | no disponible en la informacion proporcionada | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks de `ModernBERT-large` ni de otros modelos de decisión calibrada directamente comparables, por lo que la comparación cuantitativa se limita a la tabla de evaluaciones frente a la referencia del autor.

## Limitaciones y advertencias

- No es un LLM: no genera texto, no mantiene conversaciones y no soporta tool calling ni razonamiento multi-paso en el sentido habitual.
- Idioma: el checkpoint servido es la raíz en inglés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente.
- Ventana corta: 512 tokens de estado y 192 de cabeza; los estados más largos se truncan y el servidor informa de ello en `usage` (`truncated`, `state_tokens_dropped`).
- Calibración mejorable: ECE de 0,172 y MAE de puntuación de 0,689 indican que las probabilidades no son perfectamente calibradas; conviene fijar umbrales con datos propios.
- Riesgo de error en decisiones de baja confianza: la paridad con la referencia cae en decisiones poco confiadas (delta máximo de 0,27 en suites de una fila), por lo que `min_confidence` debería configurarse explícitamente.
- La API no es compatible con OpenAI: los clientes deben adaptarse a las formas de petición y respuesta propias del modelo, o usar el shim para agentes `laya`.
- Dependencia de hardware propietario: sin acelerador Tenstorrent p150 o p150x4 no hay una ruta de despliegue documentada.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del checkpoint base `convaiinnovations/laya`, no disponible en la información proporcionada.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en octubre de 2026; se trata de un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tt-hous/laya-p150
- Modelo base original: https://huggingface.co/convaiinnovations/laya
- Encoder base: https://huggingface.co/answerdotai/ModernBERT-large
- Repositorio de tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
