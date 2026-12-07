# tablinum/Moon-Beam-2-8B-A1B-GGUF

## Resumen

Moon-Beam 2 · 8B-A1B · GGUF es la distribucion cuantizada en formato GGUF del modelo Moon-Beam 2, un mixture of experts (MoE) "looped" desarrollado por tablinum. El modelo combina 7.895.760.800 parametros totales con aproximadamente 1.000 millones de parametros activos por token, y esta entrenado para una ventana de contexto de 3.145.728 posiciones mediante escalado YaRN con factor 24 sobre una longitud nativa de 131.072 tokens. Su rasgo distintivo es una arquitectura de doble pasada (loop) que requiere un runtime especifico de llama.cpp, aunque tambien se ofrecen ficheros de una sola pasada compatibles con llama.cpp estandar.

El modelo se presenta como una pieza dentro de un sistema mayor: el autor sostiene que la memoria de largo plazo "pertenece al harness" y no solo al modelo. En el estudio Staircase, Moon-Beam 2 por si solo responde correctamente el 8% de las tareas de conversacion larga, pero alcanza el 77% cuando terrabeam (el ledger de sesion) le proporciona extractos recuperados, y el 99% cuando recibe directamente la evidencia relevante, hasta 3 millones de tokens. Esto lo posiciona como un modelo pensado para integrarse en pipelines de recuperacion y orquestacion, mas que como un modelo autonomo de memoria larga.

La relevancia actual del lanzamiento radica en su combinacion de tamano contenido (8B totales, 1B activos), contexto extremo (3M tokens) y licencia MIT, junto con variantes Lite-Beam que reducen el peso hasta 2,07 GB para maquinas pequenas. Es, sin embargo, un modelo con limitaciones reconocidas por el propio autor en cuanto a recuperacion de informacion dentro de conversaciones, lo que conviene tener en cuenta antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) "looped" con doble pasada; transformer con escalado YaRN |
| Parametros totales | 7.895.760.800 (aproximadamente 8B) |
| Parametros activos | Aproximadamente 1B por token |
| Longitud de contexto | 3.145.728 tokens (3M); nativa 131.072; YaRN factor 24 |
| Tipos de cuantizacion | GGUF cuantizado (variantes Lite-Beam v2.1 hasta 2,07 GB); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 90,1 GB); safetensors en el modelo base |
| Modelo base | tablinum/Moon-Beam-2-8B-A1B |
| Runtime requerido (ficheros -LOOP) | mbloop-b2 (fork de llama.cpp con soporte de loop) |
| Runtime alternativo | llama.cpp estandar para ficheros de una sola pasada |

## Arquitectura y entrenamiento

Moon-Beam 2 es un mixture of experts con unos 8B parametros totales y aproximadamente 1B activos por token, disenado con una arquitectura "looped" de doble pasada. El modelo base parte de una ventana nativa de 131.072 tokens y se extiende a 3.145.728 posiciones mediante YaRN con factor 24 (parametros beta_fast 32, beta_slow 1, factor de atencion 1.318), configuracion almacenada en los metadatos del GGUF y aplicada automaticamente. El entrenamiento se organizo en varias etapas: una primera fase de retrofit del loop con LoRA (0,29% de los parametros) mas un adaptador de reentrada y routers por banda, sobre 14 millones de tokens y 131K de contexto; un Checkpoint 1 con entrenamiento continuado de todos los 8B parametros con el loop (2.278 pasos, aproximadamente 300 millones de tokens); y una etapa final de contexto largo con ventanas de entrenamiento de 393.216 tokens que llevo el modelo hasta las 3M posiciones.

Un detalle tecnico relevante es que la etapa de contexto largo se entreno principalmente con libros, articulos cientificos y tareas de recuperacion tipo needle, con poca conversacion y sin documentos editados. Segun las notas del autor, esto tuvo un coste: el retrofit del loop redujo el rendimiento entre 10 y 25 puntos, y la etapa de contexto largo otros 35 a 55 puntos en recuperacion de corto alcance dentro de una conversacion en curso. El modelo conserva la capacidad de leer evidencia en un prompt de 3M tokens (needles al 60-90% hasta 2M), pero pierde capacidad de encontrar la informacion por si solo, lo que justifica el diseno con el ledger de sesion externo.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de contexto extremo de hasta 3.145.728 tokens.
- Recuperacion de informacion (needle-in-a-haystack) con precision del 60-90% hasta 2M tokens cuando la evidencia esta en el prompt.
- Razonamiento multi-paso dentro de conversaciones largas cuando se le proporciona la evidencia relevante (99% en Staircase con evidencia directa).
- Integracion con harness externo (terrabeam) para recuperacion de memoria de sesion mediante ledger.
- Soporte de cuantizacion agresiva (Lite-Beam v2.1) para despliegue en maquinas de bajos recursos.
- Capacidad de doble pasada (loop) para mejorar el procesamiento, disponible solo con el runtime mbloop-b2.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Analisis de conversaciones de negocio de muy largo recorrido: con 3M tokens de contexto y el ledger de terrabeam, el modelo puede responder preguntas sobre historiales de atencion al cliente de millones de tokens, recuperando extractos relevantes y respondiendo con hasta 313 tokens nuevos por seguimiento.
- Procesamiento de documentacion tecnica extensa: lectura de manuales, papers o libros completos en un unico prompt para extraer respuestas concretas, aprovechando la ventana de 3M posiciones y la precision needle del 60-90% hasta 2M tokens.
- Pipelines de retrieval-augmented generation (RAG) a gran escala: el modelo actua como consumidor final de evidencia recuperada por un sistema externo, escenario en el que alcanza el 99% de acierto en Staircase.
- Despliegue en hardware de consumo: las variantes Lite-Beam v2.1 (desde 2,07 GB) permiten ejecutar el modelo en equipos modestos con llama.cpp, util para prototipado y pruebas locales.
- Investigacion sobre memoria y contexto largo: el modelo y el estudio Staircase sirven como banco de pruebas para evaluar tecnicas de recuperacion, ledgers de sesion y disenos de harness.
- Agentes conversacionales con historial persistente: integrado con terrabeam, el modelo puede mantener coherencia en conversaciones de millones de tokens, aunque la busqueda de informacion recae en el harness.
- Experimentacion con arquitecturas MoE y looped: util para investigadores que quieran estudiar el efecto del loop de doble pasada y el escalado YaRN en modelos de 8B.

## Benchmarks y rendimiento

Los datos disponibles provienen del estudio Staircase del propio autor (conversacion de negocio que crece de 8K a 3M tokens). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Escenario (Staircase) | Moon-Beam 2 |
|---|---|
| Modelo solo | 8% |
| Con ledger de terrabeam | 77% |
| Con evidencia directa (gold) | 99% |
| Recall a 2,9M tokens | 100% |
| Nuevos tokens por seguimiento | maximo 313 |
| Needle hasta 2M tokens | 60-90% |

Comparativa del efecto del ledger en otros modelos (segun el autor):

| Modelo | Solo | Con ledger |
|---|---|---|
| Qwen3-8B | 68% | 96% |
| Llama-3.1-8B | 76% | 92% |
| Gemma-3-12B | 66% | 84% |
| Qwen2.5-7B-1M | 59% | 84% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repo GGUF ocupa 90,1 GB en total, pero las variantes Lite-Beam v2.1 reducen el peso hasta 2,07 GB.
- GPU recomendadas: no especificadas en la informacion; el runtime mbloop-b2 ofrece binarios para Linux x64 con CUDA 12.8, CPU, Linux arm64 y macOS arm64.
- Cabe en GPU de consumo: si, mediante las variantes Lite-Beam v2.1 (desde 2,07 GB), aunque el contexto maximo dependera de la VRAM disponible.
- Opciones de despliegue: llama.cpp estandar (ficheros de una sola pasada), mbloop-b2 (ficheros -LOOP, fork de llama.cpp con soporte de loop), terrabeam (selecciona el runtime automaticamente).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Staircase (solo / con ledger) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 2 8B-A1B | 8B totales, ~1B activos | 3M | 8% / 77% | MIT | GGUF y safetensors |
| Qwen3-8B | 8B | no disponible | 68% / 96% | no disponible | no disponible |
| Llama-3.1-8B | 8B | no disponible | 76% / 92% | no disponible | no disponible |
| Gemma-3-12B | 12B | no disponible | 66% / 84% | no disponible | no disponible |
| Qwen2.5-7B-1M | 7B | 1M | 59% / 84% | no disponible | no disponible |

Los datos de rendimiento de los modelos comparados provienen del estudio del propio autor y se refieren unicamente a la tarea Staircase; no constituyen una comparacion general de capacidades.

## Limitaciones y advertencias

- Recuperacion autonoma debil: el modelo por si solo responde solo el 8% de las tareas Staircase y falla ya a 8K tokens en conversaciones; depende de un harness externo para localizar informacion.
- Regresion respecto a la version anterior: el autor reconoce que Moon-Beam 2 queda por detras de su predecesor en recall dentro de una conversacion en curso, debido al coste del retrofit del loop y de la etapa de contexto largo.
- Entrenamiento sesgado a libros, papers y needles: la etapa de contexto largo incluyo poca conversacion y ningun documento editado, lo que limita su rendimiento en tareas conversacionales y de documentos modificados.
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles.
- Requiere runtime especifico para los ficheros -LOOP: sin mbloop-b2, hay que usar los ficheros de una sola pasada, con posible perdida de capacidades del loop.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos generativos; la dependencia de evidencia externa sugiere precaucion en produccion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar las dependencias del runtime (mbloop-b2) y del harness terrabeam.
- Estado de lanzamiento: las evaluaciones finales a traves de terrabeam seguian en curso en el momento de la publicacion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Descarga de ficheros GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF/tree/main
- Runtime mbloop-b2 (llama.cpp con loop): https://github.com/chadstthomas-svg/llama.cpp/releases/tag/mbloop-b2
- Estudio Staircase (Space): https://huggingface.co/spaces/tablinum/memory-belongs-to-the-harness
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- GGUF Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- Adaptador Research: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- GGUF Preview Checkpoint 1: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
