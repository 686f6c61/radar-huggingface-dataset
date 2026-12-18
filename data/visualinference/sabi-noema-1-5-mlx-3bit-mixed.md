# VisualInference/Sabi-Noema-1.5-MLX-3bit-Mixed

## Resumen

Sabi-Noema-1.5-MLX-3bit-Mixed es una cuantización de 3 bits en formato MLX del modelo base sabicap/sabi-noema-1.5, portada de forma independiente por VisualInference para su ejecución en Apple Silicon. Se trata de la variante más pequeña de una serie de builds MLX (3, 4, 5, 6 y 8 bits, más una "Agent Mixed"), y reduce el peso del decodificador a 11,83 GiB, lo que permite ejecutar el modelo en equipos con memoria unificada moderada.

El modelo emplea una arquitectura híbrida que combina atención completa con capas DeltaNet (atención lineal recurrente) y un mecanismo propietario denominado LoopRes, que ejecuta dos pasadas sobre las capas 16–47 del decodificador, realizando 96 visitas a 64 capas físicas con estados de atención y recurrentes separados para cada visita. Adicionalmente, el repositorio incluye un codificador visual opcional (0,86 GiB) para entrada de imágenes y fotogramas de vídeo.

La relevancia de esta ficha radica en que documenta una cuantización agresiva (3,78 bits por peso de media) con resultados de fidelidad medidos frente a los pesos BF16 originales: divergencia KL de 0,020368 en respuestas cortas y 0,002128 en trazas de tool calling, con 384/384 coincidencias top-1 en la traza de herramientas. Es un caso práctico de cuantización mixta selectiva (4 bits en embeddings, cabeza de salida, matrices de atención completa y QKV de DeltaNet; 3 bits en el resto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa, capas DeltaNet (atención lineal recurrente) y mecanismo LoopRes de doble pasada (96 visitas a 64 capas físicas) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no se debe inferir del tamaño de los pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit mixto (grupos afines de 64; 4 bits en embedding, cabeza de salida, matrices de atención completa y QKV de DeltaNet; 3 bits en el resto; proyecciones pequeñas de decay/update de DeltaNet sin cuantizar; 23 tensores de router promovidos a FP32) |
| Idiomas soportados | no disponible (las pruebas locales incluyen traducción español y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, con código personalizado `custom_code`) |

## Arquitectura y entrenamiento

El decodificador sigue una arquitectura híbrida: combina capas de atención completa con capas DeltaNet, un mecanismo de atención lineal recurrente con proyecciones de decay y update. Sobre esta base se aplica LoopRes, un esquema de doble pasada que recorre las capas 16–47 dos veces, lo que resulta en 96 visitas a 64 capas físicas con estados de atención y recurrentes independientes por visita. Cargar el decodificador como un Qwen estándar omitiría esta segunda pasada aprendida, por lo que es imprescindible habilitar `trust_remote_code` y revisar `noema.py`.

La cuantización se realizó con grupos afines de 64 y precisión mixta: 4 bits para embedding, cabeza de salida, matrices de atención completa y QKV de DeltaNet; 3 bits para el resto de matrices empaquetadas. Las proyecciones pequeñas de decay y update de DeltaNet permanecen sin cuantizar, se convirtieron los layouts de convolución, se aplicaron offsets de RMSNorm en FP32 y se promovieron 23 tensores de router desde el adaptador fijado a FP32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional con plantilla de chat que soporta niveles de razonamiento (`xhigh` por defecto, además de `low` y `medium`) y modo de pensamiento desactivable (`enable_thinking=False`).
- Tool calling / function calling con llamadas estructuradas del asistente (argumentos en diccionario) y mensajes de resultado de tipo `tool`; el cliente decide qué llamadas ejecutar.
- Razonamiento multi-paso y agentes: las pruebas locales incluyen una simulación de seis turnos con 14 llamadas a herramientas, corrección de un objetivo de test y recuerdo de un ID anterior.
- Capacidades multilingües verificadas en pruebas locales con traducción español y chino.
- Razonamiento aritmético y de intervalos (modo de bajo esfuerzo).
- Edición de código Python (dos ediciones simuladas en las pruebas locales).
- Visión opcional mediante un codificador visual separado (0,86 GiB) para imágenes y fotogramas de vídeo, con decodificación greedy y pensamiento desactivado en esa ruta.
- Recuperación de herramientas tras mover ficheros (moved-file tool recovery).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con plantilla de chat y tool calling estructurado, integrándose con APIs de backoffice mediante mensajes `tool`; su tamaño de 11,83 GiB permite desplegarlo en estaciones Apple Silicon sin GPU dedicada.
- Agentes de edición de código: las pruebas locales validan ediciones de Python y edición/validación de un fichero JSON temporal mediante API local, por lo que es adecuado para asistentes de refactorización con verificación posterior.
- Automatización de flujos con herramientas: la traza de 16.522 tokens con 384 posiciones de asistente y 384/384 coincidencias top-1 frente a BF16 indica que el tool calling es fiable incluso en cuantización de 3 bits.
- Análisis de imágenes y vídeo en local: con el codificador visual opcional y `run_vision.py` se pueden procesar imágenes sueltas o secuencias de fotogramas (por ejemplo, a 2 fps) para descripción de contenido o detección de cambios.
- Traducción y asistencia multilingüe: las pruebas locales cubren traducción español-chino, útil para pipelines de localización en equipos de desarrollo.
- Razonamiento con presupuesto de cómputo ajustable: los niveles `low`, `medium` y `xhigh` permiten reducir latencia en tareas simples (modo `low` o pensamiento desactivado) y aumentar profundidad en tareas complejas.
- Prototipado e investigación en Apple Silicon: al ser la build más pequeña de la serie (1,39 GiB menos que Agent Mixed), facilita experimentos en portátiles con memoria unificada limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye comprobaciones locales de fidelidad frente a los pesos BF16 originales en un M5 Max con 36 GiB:

| Build | GiB | Bits/peso | KL cortas ↓ | KL tools ↓ | Top-1 tools | Preguntas | Decode tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3-bit Mixed | 11,83 | 3,78 | 0,020368 | 0,002128 | 384/384 | 19/24 | 16,5 |
| Agent Mixed | 13,21 | 4,22 | 0,011682 | 0,001254 | 383/384 | 20/24 | 16,4 |
| 4-bit | 14,17 | 4,52 | 0,007019 | 0,001008 | 383/384 | 20/24 | 15,7 |
| 5-bit | 17,30 | 5,52 | 0,001830 | 0,000226 | 383/384 | 21/24 | 12,4 |
| 6-bit | 20,43 | 6,52 | 0,000525 | 0,000090 | 384/384 | 19/24 | 9,8 |
| 8-bit | 26,68 | 8,52 | 0,000212 | 0,000027 | 384/384 | 19/24 | 9,1 |

La referencia BF16 obtuvo 20/24 en las 24 preguntas de opción múltiple. La KL mide la divergencia media de vocabulario completo en nats por posición muestreada, evaluada sobre 136 posiciones de respuesta corta y 384 posiciones de asistente en una conversación de herramientas de 16.522 tokens. La velocidad de decodificación se midió en un ejercicio Python independiente de dos ediciones y excluye el procesamiento de prompt y la carga del modelo. La propia model card advierte de que estas comprobaciones limitadas no establecen el rendimiento en los benchmarks del modelo original ni en toda la longitud de contexto configurada.

## Requisitos de hardware

- VRAM/memoria unificada: 11,83 GiB de pesos del decodificador; hay que dejar margen para la caché de prompt, búferes temporales, macOS y otras aplicaciones. Con el codificador visual se añaden 0,86 GiB.
- GPU recomendadas: Apple Silicon con memoria unificada; las pruebas se realizaron en un M5 Max con 36 GiB.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (el repo completo ocupa 13,6 GB).
- Opciones de despliegue: `mlx-lm` (probado con mlx 0.32.5, mlx-lm 0.32.2 y transformers 5.27.1, Python 3.12), con `--trust-remote-code` obligatorio; para visión, `run_vision.py` con torch 2.16.0, torchvision 0.29.2 y pillow 13.0.0.
- Latencia y throughput: 16,5 tok/s de decodificación en M5 Max con 36 GiB (excluyendo preprocesado de prompt y carga); `prefill_step_size` de 256 recomendado en los ejemplos.

## Comparativa con modelos similares

| Build | GiB | Bits/peso | KL cortas ↓ | KL tools ↓ | Preguntas | Decode tok/s |
|---|---:|---:|---:|---:|---:|---:|
| 3-bit Mixed (este) | 11,83 | 3,78 | 0,020368 | 0,002128 | 19/24 | 16,5 |
| Agent Mixed | 13,21 | 4,22 | 0,011682 | 0,001254 | 20/24 | 16,4 |
| 4-bit | 14,17 | 4,52 | 0,007019 | 0,001008 | 20/24 | 15,7 |
| 5-bit | 17,30 | 5,52 | 0,001830 | 0,000226 | 21/24 | 12,4 |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada. Frente a las otras builds de la misma serie, la 3-bit Mixed es la más pequeña y rápida en decodificación, pero con mayor divergencia KL y una pregunta menos acertada en las pruebas de opción múltiple (19/24 frente a 20/24 en Agent Mixed y 4-bit, y 21/24 en 5-bit).

## Limitaciones y advertencias

- La cuantización de 3 bits introduce divergencia frente a BF16 (KL de 0,020368 en respuestas cortas), con cinco de 136 tokens top modificados en la comparación de respuesta corta.
- Es obligatorio revisar `noema.py` antes de habilitar `custom_code`; cargar el decodificador como un Qwen estándar omite la segunda pasada LoopRes por las capas 16–47.
- Las comprobaciones locales son limitadas (24 preguntas, trazas fijas) y no garantizan el rendimiento en los benchmarks del modelo original ni en toda la longitud de contexto configurada.
- Con pensamiento desactivado, 3-bit Mixed y Agent Mixed devolvieron rangos correctos como objetos donde el verificador estricto esperaba pares.
- La ruta de visión usa decodificación greedy con pensamiento desactivado; los fotogramas deben tener dimensiones iguales y orden cronológico.
- No se dispone de información sobre sesgos, idiomas oficialmente soportados ni riesgos de alucinación más allá de lo indicado.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.
- El modelo base es sabicap/sabi-noema-1.5; esta build es un port independiente de VisualInference y no está verificada por el autor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-3bit-Mixed
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Revisión fijada del modelo base: https://huggingface.co/sabicap/sabi-noema-1.5/tree/5124b31c9d04218c82623a0bd963a4db5e16ef99
- Colección Apple Silicon MLX: https://huggingface.co/collections/VisualInference/sabi-noema-15-apple-silicon-mlx-6b25607b18ace0fdfd39400c
- Código del decodificador (noema.py): https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-3bit-Mixed/blob/main/noema.py
- Runner de visión (run_vision.py): https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-3bit-Mixed/blob/main/run_vision.py
- Directorio del codificador visual: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-3bit-Mixed/tree/main/vision
