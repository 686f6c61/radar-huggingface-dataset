# Xylolabs/CodonFM-Encodon-5B-v1-Tenstorrent-Tensix

## Resumen

CodonFM-Encodon-5B-v1-Tenstorrent-Tensix es una versión cuantizada del modelo genómico nvidia/CodonFM-Encodon-5B-v1, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent mediante el stack tt-metal/ttnn. El modelo original es un encoder tipo masked language model especializado en secuencias de codones (tripletes de ADN que codifican aminoácidos), con 24 capas, dimensión de 4096, 32 cabezas de atención, FFN de 16384 y un vocabulario de solo 69 tokens de codón. Esta variante no altera la arquitectura: reemplaza los pesos lineales por matrices en formato block-floating-point (bfloat8_b y bfloat4_b) que se almacenan como tensores BF16 con valores exactamente sobre la rejilla de cuantización de tt-metal.

La relevancia de esta publicación es doble. Por un lado, demuestra que es posible cuantizar a 4 y 8 bits por bloque un modelo biológico de 5B parámetros manteniendo una fidelidad prácticamente indistinguible del modelo FP32: la divergencia KL en la predicción de codones enmascarados es del orden de 1e-9 y la coincidencia top-1 es del 100%. Por otro, es un ejemplo de portabilidad de modelos de transformers a hardware no NVIDIA (Tenstorrent Tensix), un ecosistema en crecimiento para inferencia de bajo consumo.

El modelo está pensado para tareas de enmascarado y reconstrucción de codones (fill-mask), es decir, predicción de codones ocultos en una secuencia genómica, lo que lo hace útil para anotación funcional, detección de variantes y modelado de secuencias biológicas. La licencia es la NVIDIA Open Model License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoPE), masked language model sobre codones |
| Parametros totales | 5B (modelo base Encodon-5B-v1) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b y bfloat4_b (block-floating-point de tt-metal); pesos lineales cuantizados, embeddings/layer norms/biases/rotary/output projection en FP32 |
| Idiomas soportados | no disponible (no aplica: vocabulario de 69 codones) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (tensores BF16 con valores en rejilla bfp8/bfp4); dos carpetas: `bfp8/` y `bfp4/` |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer de 24 capas con embeddings rotatorios (RoPE), dimensión oculta d=4096, 32 cabezas de atención, FFN de 16384 y un vocabulario de 69 codones. La cabeza de salida es una proyección MLM de 69 dimensiones (model.cls.0). No se trata de un modelo generativo autoregresivo, sino de un masked language model: se enmascaran posiciones de la secuencia y el modelo predice el codón correcto en cada posición, lo que permite obtener representaciones contextuales de secuencias de ADN a nivel de codón.

Esta variante concreta no reentrena el modelo: aplica cuantización post-entrenamiento sobre los pesos del checkpoint `b8e3a305`. Las capas lineales se cuantizan con dos estrategias: bfloat8_b mediante Hessian OBS más descenso por coordenadas, y bfloat4_b mediante OBS con exponente expandido y descenso por coordenadas con Hessiana completa. Las matrices resultantes se almacenan como tensores BF16 cuyos valores caen exactamente sobre la rejilla de tt-metal, de modo que el empaquetado es idempotente. Embeddings, layer norms, biases, frecuencias rotatorias y la proyección de salida de 69 codones permanecen en FP32; la proyección MLM intermedia se cuantiza a bfloat8_b en ambas carpetas. No se dispone de información sobre el dataset de entrenamiento original (tokens, composición, RLHF/DPO) en esta ficha.

## Capacidades

- Predicción de codones enmascarados (fill-mask) sobre secuencias genómicas.
- Representaciones contextuales de secuencias de ADN a nivel de codón (24 capas, d=4096).
- Reconstrucción de posiciones ocultas en secuencias codificantes.
- Análisis de variantes: comparación de probabilidades de codón entre secuencias de referencia y variantes.
- Inferencia cuantizada sobre hardware Tenstorrent Tensix (bfp8 y bfp4).
- Soporte de tool calling / function calling: no disponible (no es un modelo de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica (vocabulario de codones).
- Capacidades especiales: thinking mode, visión, audio: no disponibles.

## Casos de uso

- Anotación funcional de secuencias codificantes: dado un gen, el modelo puede enmascarar codones y estimar la probabilidad contextual de cada uno, útil para priorizar variantes candidatas en estudios de asociación.
- Detección de variantes no sinónimas: comparando la probabilidad del codón de referencia frente al alternativo en la misma posición, se obtiene una puntuación de plausibilidad que ayuda a filtrar variantes en pipelines de genómica clínica.
- Modelado de secuencias para predicción de splicing o elementos regulatorios: las representaciones internas del encoder pueden usarse como features en modelos downstream de clasificación de secuencias.
- Filtrado de secuencias sintéticas: en pipelines de diseño génico, el modelo puede puntuar la naturalidad de codones generados y descartar secuencias improbables.
- Despliegue en hardware de bajo consumo: al estar cuantizado a bfp4/bfp8 y adaptado a tt-metal, permite ejecutar un modelo de 5B en aceleradores Tenstorrent sin GPU NVIDIA, útil en entornos con restricciones de suministro o de consumo energético.
- Investigación en cuantización de modelos biológicos: sirve como referencia reproducible para estudiar la degradación de un encoder genómico bajo cuantización block-floating-point a 4 y 8 bits.
- Precomputación de embeddings de ADN a escala: generar representaciones de grandes corpus genómicos en hardware Tensix para su uso en búsqueda por similitud o clustering.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de codones. La model card sí reporta métricas de fidelidad de la cuantización frente al modelo FP32:

| Metrica | bfp8 | bfp4 |
|---|---|---|
| KL en codón enmascarado vs FP32 | 3.20e-09 | 7.33e-09 |
| Coincidencia top-1 | 100.00% | 100.00% |
| Coseno de estados ocultos | 1.000000 | 0.999996 |
| Tamano almacenado | 9.71 GB | 9.71 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 19.4 GB (ambas carpetas); cada carpeta pesa 9.71 GB en disco. La inferencia requiere cargar al menos una carpeta completa (bfp8 o bfp4) más buffers de activación.
- GPU recomendadas: no aplica directamente; el modelo está empaquetado para aceleradores Tenstorrent Tensix vía tt-metal/ttnn.
- Compatibilidad con GPU consumer: no disponible para GPU NVIDIA/AMD convencionales; el formato de pesos está pensado para tt-metal.
- Opciones de despliegue: tt-metal/ttnn; la librería declarada es transformers, pero la ejecución óptima requiere el stack de Tenstorrent. vLLM, llama.cpp, Ollama o TGI no están soportados para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| CodonFM-Encodon-5B-v1-Tenstorrent-Tensix | 5B | no disponible | bfp8 / bfp4 | nvidia-open-model-license | Tenstorrent Tensix |
| nvidia/CodonFM-Encodon-5B-v1 (base) | 5B | no disponible | FP32/FP16 | nvidia-open-model-license | GPU NVIDIA |
| Otros encoders genómicos tipo DNABERT/Nucleotide Transformer | no disponible | no disponible | FP16/INT8 | variable | GPU convencional |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en codones: no es un modelo de lenguaje general ni de instrucciones; no debe usarse para generación de texto libre.
- Riesgo de alucinación: en el contexto de predicción de codones, puede asignar alta probabilidad a codones plausibles pero biológicamente inviables; requiere validación experimental.
- Sesgos: pueden reflejar sesgos del corpus genómico de entrenamiento del modelo base (especies, regiones del genoma sobrerrepresentadas); no disponible en detalle.
- Limitaciones de contexto: la longitud máxima de secuencia no está documentada en esta ficha.
- Restricciones de licencia: NVIDIA Open Model License; revisar los términos antes de uso comercial, ya que no es una licencia permisiva tipo Apache o MIT.
- Caveat de producción: el formato de pesos está atado a tt-metal; no es portable a otros backends sin reconversión. La cuantización bfp4 mantiene una fidelidad excelente en las métricas reportadas, pero no se han publicado evaluaciones downstream independientes.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/CodonFM-Encodon-5B-v1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/CodonFM-Encodon-5B-v1
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Repositorio de cuantización Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Stack tt-metal/ttnn: no disponible en la información proporcionada.
