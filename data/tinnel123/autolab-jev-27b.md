# tinnel123/autolab-jev-27b

## Resumen

autolab-jev-27b es un modelo de clasificación y toma de decisiones de una sola pasada ("System One") desarrollado por el usuario tinnel123, construido sobre el backbone híbrido Qwen3.5-27B (Gated DeltaNet más atención completa). No es un modelo generativo al uso: su salida es una selección de opción única mediante una cabeza de lectura de código FP32 de 255 ranuras, lo que lo orienta a tareas de elección forzada, clasificación y enrutamiento de decisiones en lugar de generación libre de texto.

El modelo se presenta acompañado de una evaluación propia, el Decision Index 0.3/0.4 Public Text Suite, sobre 140.178 peticiones puntuables (312.320 preguntas, 37 benchmarks repartidos en 5 áreas), con un resultado de Decision Index (Balanced Skill) de 72,84. Es relevante porque propone un formato de inferencia alternativo (`d3-code-readout-v1`) para tareas de decisión, con un servidor HTTP propio (`/v1/systemone`) y un kit de evaluación reproducible.

El repositorio tiene un tamaño declarado de 0,0 GB y cero descargas en el momento de redactar esta ficha, por lo que debe considerarse un modelo experimental de autor individual, no un artefacto consolidado. La licencia es Apache-2.0 y el modelo base declarado es Qwen/Qwen3.5-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención completa (backbone Qwen3.5-27B), con cabeza de lectura de código FP32 de 255 ranuras |
| Parametros totales | 27B (heredados del backbone Qwen3.5-27B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 para el backbone y FP32 para la cabeza de lectura) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model-00001..00011.safetensors en BF16 y readout.safetensors en FP32); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-27B, una arquitectura híbrida que combina capas Gated DeltaNet (atención lineal recurrente) con capas de atención completa. Sobre ese backbone se añade una cabeza de lectura de código FP32 no calibrada de 255 ranuras (`d3-code-readout-v1`), que realiza una lectura sobre el último token restringida a los códigos de opción válidos y selecciona mediante `argmax`. La atención se configura como `noncausal_full_attention`, es decir, no causal y de ventana completa.

El formato de inferencia realiza una única pasada hacia delante por pregunta, con códigos de opción de un solo token, temperatura 1,02, sin truncamiento (0 truncados, 0 rechazados, 0 no soportados) y con promediado de permutaciones desactivado. No se proporcionan datos sobre el conjunto de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF, DPO o ajuste supervisado; esa información no está disponible en la documentación publicada.

## Capacidades

- Selección de opción única entre hasta 255 alternativas por pregunta, mediante lectura de código y `argmax`.
- Clasificación de texto y enrutamiento de decisiones (pipeline declarado: text-classification).
- Extracción de características (tag feature-extraction en el repositorio).
- Tareas de conocimiento y razonamiento, comprensión del lenguaje, recuperación y clasificación, herramientas y automatización, y artes y gusto humano, según las cinco áreas del Decision Index.
- Servicio HTTP propio mediante el endpoint `/v1/systemone` (`d3_server.py`).
- Integración con el kit oficial Decision Index, tanto con motor en proceso (`d3_engine:D3Engine`) como con motor HTTP.
- Uso directo con `transformers` a través del método `system_one(state, questions)`.
- No se declara soporte de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede recibir el texto de la incidencia como `state` y un conjunto cerrado de categorías como `options`, devolviendo la etiqueta seleccionada en una sola pasada, lo que encaja con su formato de elección forzada.
- Enrutamiento de decisiones en pipelines de automatización: con hasta 255 opciones por pregunta, se puede usar para decidir la siguiente acción de un flujo (reintentar, escalar, cerrar) sin generación de texto libre.
- Evaluación comparativa de sistemas de decisión: el modelo se integra con el Decision Index kit y su motor HTTP, de modo que sirve como referencia reproducible en pruebas de selección múltiple.
- Moderación y etiquetado de contenido: la cabeza de lectura sobre opciones discretas permite asignar categorías predefinidas a textos en lote, con `batch_size` configurable en el motor en proceso.
- Extracción de características para sistemas de recuperación: el tag feature-extraction sugiere su uso para obtener representaciones del backbone Qwen3.5-27B en tareas de búsqueda o clasificación posterior.
- Investigación sobre formatos de inferencia alternativos: el esquema `d3-code-readout-v1`, con lectura FP32 y atención no causal, es un objeto de estudio para quien investigue decodificación restringida a opciones frente a generación autoregresiva.
- Servicio de decisión como microservicio: el servidor `d3_server.py` expone `/v1/systemone` por HTTP, lo que permite desplegarlo detrás de una API interna para que otros servicios consulten decisiones discretas.

## Benchmarks y rendimiento

Resultados publicados por el autor en el Decision Index 0.3/0.4 Public Text Suite, sobre 140.178 de 140.178 peticiones puntuables (312.320 preguntas, 37 benchmarks, 5 áreas):

| Metrica | Valor |
|---|---:|
| Decision Index (Balanced Skill) | 72,84 |
| Balanced Raw | 79,52 |
| Breadth Skill | 72,33 |
| Peticiones completadas | 140.178 / 140.178 (complete: true, 0 errores) |

| Area | Benchmarks | Skill | Raw |
|---|---:|---:|---:|
| Knowledge & Reasoning | 11 | 63,63 | 70,29 |
| Language Understanding | 9 | 76,34 | 83,28 |
| Retrieval & Classification | 6 | 71,57 | 78,83 |
| Tools & Automation | 5 | 88,92 | 90,31 |
| Arts & Human Taste | 6 | 60,74 | 75,33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores corresponden exclusivamente al índice propio del autor y no son directamente comparables con esos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: con backbone de 27B en BF16, se necesitan aproximadamente 54 GB solo para los pesos, más la cabeza de lectura FP32 y el estado de activaciones; no se publican estimaciones oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con al menos 80 GB de memoria para ejecutar en BF16 sin cuantización. No se documenta soporte de cuantización, por lo que no se puede confirmar su funcionamiento en configuraciones de menor precisión.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 24-48 GB en BF16, según el tamaño de los pesos declarados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, el motor en proceso del Decision Index (`d3_engine:D3Engine`) y el servidor HTTP propio `d3_server.py` con endpoint `/v1/systemone`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica `batch_size=8` como ejemplo en la evaluación en proceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autolab-jev-27b | 27B | no disponible | Decisión de opción única sobre backbone híbrido Qwen3.5-27B | Apache-2.0 | Hugging Face (repo de 0,0 GB, 0 descargas) |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | Generación de texto y razonamiento | no disponible en la información proporcionada | Hugging Face |
| Modelos de clasificación tipo BERT/RoBERTa | 0,1-0,4B | 512 tokens típicamente | Clasificación supervisada por etiquetas fijas | Apache-2.0 o MIT habitualmente | Amplia |

La comparación con alternativas de la misma categoría (modelos de decisión de opción única con cabeza de lectura) no está disponible: no se conocen otros modelos publicados con el formato `d3-code-readout-v1`. Frente al backbone Qwen3.5-27B, la diferencia es el propósito (clasificación frente a generación) y la cabeza de lectura añadida; frente a clasificadores pequeños tipo BERT, la diferencia es el tamaño (27B frente a cientos de millones de parámetros) y el número de opciones soportadas (255 frente a un conjunto fijo de etiquetas).

## Limitaciones y advertencias

- La cabeza de lectura es explícitamente no calibrada, por lo que las puntuaciones no deben interpretarse como probabilidades.
- El modelo no genera texto libre: solo selecciona entre opciones proporcionadas, lo que limita su uso a tareas de elección forzada.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni evaluación en idiomas distintos del inglés; los idiomas soportados no están declarados.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de selección errónea cuando la respuesta correcta no está entre las opciones o cuando la pregunta excede la ventana de contexto (no documentada).
- El repositorio tiene 0 descargas y 0 likes, y un tamaño declarado de 0,0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el artefacto es muy reciente; conviene verificar la integridad antes de usarlo en producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; debe auditarse antes de desplegar.
- Licencia Apache-2.0, que permite uso comercial, pero el aviso de licencia del modelo base Qwen3.5-27B debe revisarse por separado, ya que no se detalla en la información proporcionada.
- El formato de inferencia depende del kit Decision Index y de su versión concreta (commit 25c6ec7), lo que introduce un acoplamiento a esa herramienta.
- No se documenta soporte de cuantización ni de motores de inferencia habituales (vLLM, llama.cpp), lo que dificulta el despliegue eficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinnel123/autolab-jev-27b
- Resultados y `scores.json`: https://huggingface.co/datasets/tinnel123/autolab-jev-27b-results
- Código y documentación: https://github.com/tinnel123666888/autolab-jev-27b
- Kit Decision Index (commit referenciado): https://github.com/apolinario/decision-index/commit/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
