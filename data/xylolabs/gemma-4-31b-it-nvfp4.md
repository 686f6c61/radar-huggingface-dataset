# Xylolabs/gemma-4-31B-it-NVFP4

## Resumen

`Xylolabs/gemma-4-31B-it-NVFP4` es una cuantización NVFP4 (FP4 E2M1 con grupos de 16, generada con ModelOpt) de `google/gemma-4-31B-it`, un modelo multimodal de tipo image-text-to-text de aproximadamente 31.000 millones de parámetros. Lo publica Xylolabs y se distribuye bajo licencia Apache-2.0, con pesos en safetensors y compatibilidad declarada con la librería `transformers`.

Su relevancia radica en reducir el peso del modelo a 32,63 GB frente al BF16 original, manteniendo una fidelidad medida frente a BF16 con KL de 0,55 en WikiText-2 (top-1 del 79,61 %), 0,37 en chat (top-1 del 83,80 %) y 0,47 en texto reservado (top-1 del 80,38 %). La cuantización se aplica sobre 180 proyecciones lineales mediante OBS/GPTQ.

Advertencia importante: el propio autor indica que el repositorio **no arranca en la versión actual de vLLM** (configuración de cuantización incompatible con los nombres de capa de vLLM y escalas guardadas por separado). Hasta que publique una build corregida, recomienda usar el modelo original o sus ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4, multimodal image-text-to-text) |
| Parametros totales | no disponible (el ID indica 31B; el recuento de parámetros de la ficha de HF no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16, ModelOpt), W4A16; etiquetado como 8-bit en los tags de HF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (32,7 GB de tamaño de repositorio) |

## Arquitectura y entrenamiento

Se trata de una conversión cuantizada del modelo base `google/gemma-4-31B-it` (revisión `842da379`), no de un entrenamiento nuevo. La cuantización NVFP4 se aplica con ModelOpt sobre 180 proyecciones lineales, usando OBS/GPTQ para compensar el error de cuantización. El esquema es W4A16: pesos en FP4 E2M1 con escalas por grupo de 16 y activaciones en 16 bits.

No se dispone de información sobre la arquitectura interna del modelo base (tipo de atención, número de capas, composición del dataset de entrenamiento, tokens vistos, uso de RLHF/DPO o innovaciones como decodificación especulativa) en la información proporcionada. La evaluación de precisión se realizó en NVIDIA H200 con PyTorch y `transformers 5.27.0`.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en los tags de HF).
- Procesamiento multimodal de entrada: pipeline `image-text-to-text`, es decir, acepta imágenes y texto y genera texto.
- Capacidad de razonamiento y respuesta a instrucciones heredada del modelo base `-it` (instruction-tuned); el detalle concreto no está disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- **Inferencia multimodal de bajo coste en GPU NVIDIA**: al ocupar 32,63 GB en NVFP4, el modelo cabe en una única GPU de 48 GB o 80 GB (A100, H100, H200) con margen para el KV cache, lo que permite desplegar un modelo de 31B con entrada de imagen sin tensor parallelism.
- **Análisis de documentos con imágenes**: el pipeline `image-text-to-text` permite extraer información de capturas, diagramas o páginas escaneadas combinadas con texto; la cuantización W4A16 reduce el coste por instancia en servidores de inferencia.
- **Asistentes conversacionales autoalojados**: la etiqueta `conversational` y la fidelidad de 0,37 de KL en el conjunto de chat (top-1 del 83,80 %) lo hacen adecuado para chatbots internos donde se prioriza reducir huella de memoria frente a la precisión máxima en BF16.
- **Evaluación comparativa de cuantizaciones**: el repositorio incluye `BENCHMARKS.md` con KL y top-1 frente a BF16 en WikiText-2, chat y texto reservado, útil como referencia para decidir entre NVFP4, GGUF u otras variantes del mismo modelo base.
- **Prototipado con `transformers`**: al cargarse con la librería `transformers` (probado con la versión 5.27.0 en PyTorch), sirve para validar pipelines de imagen-texto en entornos de investigación antes de pasar a un servidor de producción.
- **Punto de partida para despliegue en GPUs Blackwell**: NVFP4 es un formato nativo de las GPU NVIDIA de última generación; este repositorio permite experimentar con ese formato de cuantización sobre un modelo de 31B, aunque conviene esperar a la build corregida para vLLM.

## Benchmarks y rendimiento

Evaluación de precisión medida en NVIDIA H200 (PyTorch, `transformers 5.27.0`, W4A16) frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 32,63 GB | 0,550583 | 79,61 % | 0,372336 | 83,80 % | 0,473569 | 80,38 % | 7/7 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con otros modelos; el autor remite a `BENCHMARKS.md` para el detalle completo de ficheros y comparaciones.

## Requisitos de hardware

- **VRAM estimada**: 32,63 GB solo para los pesos en NVFP4; hay que añadir el KV cache y los buffers de activación, por lo que en la práctica se necesita una GPU de 48 GB o superior para contextos moderados.
- **GPU recomendadas**: NVIDIA H200 (entorno de medida del autor), H100 y A100 de 80 GB; NVFP4 es un formato pensado para GPU NVIDIA con soporte de FP4.
- **GPU de consumo**: no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) por el tamaño de los pesos; para ese rango habría que usar los ficheros GGUF del autor.
- **Opciones de despliegue**: `transformers` (probado con 5.27.0 en PyTorch). vLLM **no funciona** con este repositorio en su versión actual según el aviso del autor (configuración de cuantización incompatible con los nombres de capa y escalas guardadas por separado). El autor ofrece ficheros GGUF en `Xylolabs/gemma-4-31B-it-GGUF` como alternativa.
- **Latencia y throughput**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-NVFP4 | no disponible (ID: 31B) | no disponible | safetensors, NVFP4 W4A16, 32,63 GB | apache-2.0 | No arranca en vLLM actual; KL 0,55 en WikiText-2 frente a BF16 |
| google/gemma-4-31B-it | no disponible (ID: 31B) | no disponible | safetensors, BF16 | no disponible en la información proporcionada | Modelo base original; recomendado por el autor mientras se corrige la build NVFP4 |
| Xylolabs/gemma-4-31B-it-GGUF | no disponible (ID: 31B) | no disponible | GGUF | no disponible en la información proporcionada | Alternativa del mismo autor para entornos llama.cpp/Ollama |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Incompatibilidad con vLLM**: el repositorio no arranca en la versión actual de vLLM (aviso del 2026-12-23); la configuración de cuantización no coincide con los nombres de capa de vLLM y algunas capas se guardaron con escalas separadas que vLLM fusiona. El autor anuncia una build corregida.
- **Pérdida de precisión por cuantización**: frente a BF16, la KL es de 0,55 en WikiText-2 con un top-1 del 79,61 %, lo que implica una degradación medible respecto al modelo original; para tareas sensibles a la precisión conviene validar con datos propios.
- **Riesgo de alucinación**: no hay datos específicos en la información proporcionada; como cualquier modelo de lenguaje, existe riesgo y debe mitigarse con verificación.
- **Idiomas y contexto**: no disponibles; no se puede confirmar el soporte multilingüe ni la ventana de contexto.
- **Licencia**: Apache-2.0 según el repositorio; los pesos derivan de `google/gemma-4-31B-it`, cuyas condiciones upstream deben revisarse en su model card antes de uso comercial.
- **Hardware**: requiere GPU NVIDIA con soporte NVFP4 y al menos 48 GB de VRAM para inferencia práctica; no es desplegable en GPU de consumo de 24 GB en este formato.
- **Madurez**: 166 descargas y 0 likes en el momento de la consulta; es una conversión reciente (creada el 2026-12-07) sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Ficheros GGUF del autor: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF
- Benchmarks detallados: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4/blob/main/BENCHMARKS.md
- Repositorio del autor (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
