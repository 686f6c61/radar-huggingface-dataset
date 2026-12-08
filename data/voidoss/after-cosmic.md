# VoidOSS/After-Cosmic

## Resumen

After-Cosmic es el repositorio sucesor de Cosmic, un proyecto de investigación de arquitecturas personalizadas desarrollado por VoidOSS. No se trata de un modelo entrenado y listo para usar, sino de la propuesta de una nueva arquitectura denominada BTT (Better Than Transformer) que sustituye a Cosmic tras su archivado oficial. El autor reconoce que Cosmic fracasó al descartar la atención token a token real, lo que impedía la vinculación fiable de contexto, y presenta BTT como una arquitectura que conserva la atención completa pero ataca los cuellos de botella de VRAM, ancho de banda y cómputo en GPUs de 8 GB.

BTT combina atención comprimida 2×, una ventana local de 16 tokens sin mezclar, fusión 2-a-1 de pares KV antiguos mediante un blender aprendido, un núcleo de transformer con bucles (capas únicas reutilizadas K veces) con caché KV compartida y refinada in-place, y un cabezal de borrador auto-especulativo. El modelo publicado en este repositorio es un experimento a pequeña escala (del orden de decenas de millones de parámetros) orientado a validar la arquitectura, no un modelo de propósito general.

La relevancia del proyecto es metodológica: demuestra que con optimizaciones de arquitectura y un optimizador propio (BTT-Adam) se puede entrenar hasta ~1.15B parámetros únicos (~3.5B efectivos) en una RTX 4060 Ti de 8 GB, frente a los ~428M de un transformer estándar con AdamW. No obstante, no hay información publicada sobre el modelo final, sus pesos, su tokenizador ni sus capacidades de inferencia general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), atención comprimida 2×, ventana local de 16 tokens, fusión KV 2-a-1, cabezal auto-especulativo |
| Parametros totales | ~9.57M únicos / ~28.7M efectivos (variante v2 reportada en benchmarks); ~9.86M únicos / ~29.6M efectivos (variante v3 experimental) |
| Parametros activos | No aplica (no es MoE); ~28.7M efectivos por bucle en v2 |
| Longitud de contexto | No disponible de forma explícita; benchmarks con T=512 y caché KV medida a T=1024 |
| Tipos de cuantizacion | No disponible (entrenamiento en BF16; BTT-Adam usa momento INT8 por bloque) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio no publica pesos; el código es PyTorch) |

## Arquitectura y entrenamiento

BTT se construye sobre un transformer con atención real token a token, pero con cuatro modificaciones principales. Primero, la dimensión de atención se reduce a la mitad (`d_attn = d_model // 2`) manteniendo RoPE a resolución completa en todas las posiciones, liberando VRAM que se reinvierte en MLPs SwiGLU más anchos. Segundo, los últimos 16 tokens se mantienen sin mezclar para sintaxis local y código, mientras que los pares KV más antiguos se fusionan 2-a-1 mediante un blender con compuerta aprendida, reduciendo a la mitad la longitud de la caché KV sin perder contexto. Tercero, el núcleo se compone de `L_unique` capas repetidas K veces (por ejemplo, 6 capas × 3 bucles = 18 capas efectivas) con embeddings por bucle y anclas de entrada, compartiendo una única caché KV refinada in-place entre bucles. Cuarto, un cabezal borrador tras el primer bucle (entrenado con pérdida auxiliar de 0.10 CE + 0.08 KL) permite decodificación especulativa sin un segundo modelo en VRAM.

El entrenamiento emplea BTT-Adam, un fork de AdamW con segundo momento factorizado por filas/columnas, momento cuantizado a INT8 por bloque con escalas FP16, pesos BF16 nativos con redondeo estocástico insesgado y actualizaciones cautelosas (`m * g > 0`). El autor reporta un estado del optimizador ~7.8× menor y una VRAM total de pesos + optimizador 4.06× menor que AdamW FP32. También se usa sequence packing sin relleno. Los benchmarks publicados corresponden a 400 pasos con T=512, es decir, un régimen de validación arquitectónica, no de entrenamiento a escala.

## Capacidades

- Generación de texto a pequeña escala: el modelo reportado es un experimento de decenas de millones de parámetros; no hay evidencia de capacidades generales de lenguaje.
- Llamada a herramientas (tool calling): la variante v3 experimental reporta 20/20 sintaxis válidas de `edit_file` y 19/20 ediciones aplicadas a disco en un test sintético.
- Edición de archivos y trayectorias de agente: el entrenamiento incluye trayectorias de tool calling y trazas de razonamiento empaquetadas.
- Decodificación especulativa auto-generada: el cabezal borrador del bucle 1 permite verificación sin pérdida con una pasada completa paralela.
- Capacidades multilingües: no disponible.
- Modo de razonamiento o thinking: no disponible; la model card menciona trazas de razonamiento como datos de entrenamiento, no como capacidad del modelo.
- Visión, audio: no disponible.

## Casos de uso

- Investigación en arquitecturas eficientes: BTT sirve como banco de pruebas para estudiar atención comprimida, transformers con bucles y cachés KV compartidas en GPUs de consumo; el código y los benchmarks permiten reproducir las comparativas frente a un transformer estándar.
- Entrenamiento en hardware limitado: el stack BTT + BTT-Adam permite entrenar modelos de hasta ~1.15B parámetros únicos (~3.5B efectivos) en una RTX 4060 Ti de 8 GB, útil para laboratorios sin acceso a A100/H100.
- Prototipado de agentes de edición de código: la variante v3 con tool calling directo sobre archivos (`edit_file`) puede emplearse para validar pipelines de agentes que modifican repositorios, aunque los resultados actuales son preliminares (11/20 tests unitarios superados).
- Estudio de decodificación especulativa sin modelo borrador: el cabezal auto-especulativo permite medir ganancias de throughput (96.5 tok/s frente a 79.5 tok/s de un transformer de 18 capas) sin coste adicional de VRAM.
- Experimentación con optimizadores de bajo consumo de memoria: BTT-Adam puede evaluarse de forma aislada como reemplazo de AdamW en otros entrenamientos con restricciones de VRAM.
- Educación y divulgación técnica: el repositorio documenta con detalle las decisiones de diseño y los compromisos de cada componente, lo que lo hace útil para explicar trade-offs de arquitectura.

## Benchmarks y rendimiento

Comparativa publicada por el autor (400 pasos, T=512, RTX 4060 Ti de 8 GB):

| Stack | Params únicos / efectivos | Capas efectivas | Val loss | Val PPL | VRAM pico entrenamiento | VRAM pesos + opt. | Caché KV (T=1024) |
|---|---|---:|---:|---:|---:|---:|---:|
| Transformer estándar + AdamW | 9.84M / 9.84M | 6 | 1.6514 | 5.21 | 702.1 MB | 112.5 MB | 4.608 KB |
| BTT v2 + AdamW | 9.57M / ~28.7M | 18 | 1.6055 | 4.98 | 843.6 MB | 109.5 MB | 1.170 KB (3.94× menor) |
| BTT v2 + BTT-Adam (BF16) | 9.57M / ~28.7M | 18 | 1.5555 | 4.74 | 640.5 MB | 27.7 MB (4.06× menor) | 1.170 KB (3.94× menor) |

Techo de parámetros entrenables medido:

| Stack | Params únicos / efectivos | VRAM pico |
|---|---|---|
| Transformer estándar + AdamW | 427.9M / 427.9M | 8.185 MB (límite de 8 GB) |
| BTT + BTT-Adam (BF16) | 411.6M / ~1.23B | 2.693 MB |
| BTT + BTT-Adam (BF16) | 902.2M / ~2.71B | 5.489 MB (techo estimado ~1.15B–1.2B únicos / ~3.5B efectivos) |

Experimento v3 (tool calling): 9.86M únicos / ~29.6M efectivos, entrenado en 68.5 s con 667 MB de pico, 20/20 sintaxis válidas de `edit_file`, 19/20 ediciones aplicadas, 11/20 tests unitarios no vistos superados (frente a 0/20 del baseline) y 93.1% de aceptación auto-especulativa. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados.

## Requisitos de hardware

- VRAM de inferencia: no disponible; el modelo publicado es un experimento de ~9.57M parámetros únicos, por lo que cabría en cualquier GPU de consumo, pero no se publican pesos ni instrucciones de inferencia.
- VRAM de entrenamiento: 640.5 MB de pico para la variante de 9.57M únicos con BTT-Adam; 5.489 MB para 902.2M únicos.
- GPU recomendadas: RTX 4060 Ti de 8 GB es el objetivo declarado; cualquier GPU con ≥8 GB debería reproducir los experimentos.
- Cabe en GPU de consumo: sí, el diseño está optimizado explícitamente para 8 GB.
- Opciones de despliegue: no disponible; no se documenta integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 96.5 tok/s en decodificación auto-especulativa frente a 79.5 tok/s de un transformer de 18 capas equivalente, medido en RTX 4060 Ti.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| After-Cosmic (BTT v2/v3) | ~9.57M únicos / ~28.7M efectivos | T=512 en benchmarks | Transformer con bucles y atención comprimida | MIT | Repositorio de investigación, sin pesos publicados |
| Transformer estándar de referencia del autor | 9.84M | T=512 | Transformer + AdamW | No aplica | Baseline interno |
| Cosmic (predecesor, archivado) | No disponible | No disponible | Sin atención token a token | MIT | Archivado |
| Alternativas comerciales de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparación con modelos de la misma categoría publicados por terceros; el autor solo compara contra su propio baseline de transformer estándar.

## Limitaciones y advertencias

- No es un modelo listo para producción: no se publican pesos, tokenizador, pipeline de inferencia ni instrucciones de uso.
- Escala experimental: los benchmarks corresponden a 400 pasos y modelos de ~10M parámetros; no hay evidencia de que la arquitectura escale a decenas de miles de millones de parámetros.
- El predecesor Cosmic fue archivado por un fallo arquitectónico reconocido (falta de atención real), lo que sugiere un historial de validación limitado.
- Los resultados de tool calling (11/20 tests unitarios) son preliminares y no garantizan fiabilidad en agentes reales.
- Sesgos conocidos: no disponible; no hay evaluación de sesgos ni de alucinación.
- Idiomas soportados: no disponible; no hay evaluación multilingüe.
- Licencia MIT permite uso comercial, pero al no haber pesos ni modelo entrenado, la aplicabilidad comercial es nula en el estado actual.
- Las cifras de VRAM y throughput son mediciones del autor en un único hardware (RTX 4060 Ti) y no han sido replicadas de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VoidOSS/After-Cosmic
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
