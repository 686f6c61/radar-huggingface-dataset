# US02/Qwen4-35B-A3B-huihui-abliterated-GB10-hybrid

## Resumen

Qwen4-35B-A3B-huihui-abliterated-GB10-hybrid es una cuantización post-entrenamiento publicada por el usuario US02 sobre el modelo abliterated de la familia Qwen4. Parte de la base huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, una variante sin entrenamiento de rechazo (abliterated) del Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35 000 millones de parámetros nominales y unos 3 000 millones activos por token. El resultado conserva la arquitectura MoE y la tokenización nativa de Qwen4, pero redistribuye la precisión de los pesos para facilitar el despliegue en hardware con memoria limitada.

La particularidad técnica de esta ficha es su esquema de cuantización híbrido, generado con NVIDIA ModelOpt 0.48.0: los expertos enrutados se almacenan en NVFP4, las proyecciones densas en FP8, la cabeza MTP (multi-token prediction) en BF16 y la tabla de embeddings por capa (n-gram) se ha re-dividido en 128 fragmentos para permitir el offload a disco en vLLM. El repositorio ocupa 66 GB y declara 39 858 509 680 parámetros reales en safetensors, por encima del nominal de 35B.

Es relevante ahora porque combina tres tendencias del ecosistema open source: la cuantización de precisión mixta orientada a aceleradores Blackwell (GB10, DGX Spark), la eliminación del comportamiento de rechazo mediante abliteration y la fragmentación de pesos para servir modelos grandes con offload de disco. La licencia es Apache 2.0. No se han publicado idiomas soportados, pipeline ni resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe), con cabeza MTP |
| Parámetros totales | 39 858 509 680 (safetensors) |
| Parámetros activos | ~3B (según denominación A3B; no verificado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (expertos enrutados), FP8 (proyecciones densas), BF16 (cabeza MTP); etiqueta 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt 0.48.0), con fragmentos model-ple-shards.safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos de la familia Qwen4, con expertos enrutados y capas densas, más una cabeza de predicción multi-token (MTP) en BF16. El modelo base es la variante abliterated de huihui-ai, que elimina la dirección de rechazo del modelo original; no se dispone de detalles sobre el dataset de abliteration ni sobre el entrenamiento original de Qwen4-35B-A3B (número de tokens, composición, RLHF/DPO) en la información proporcionada.

La innovación de esta publicación es la cuantización híbrida con NVIDIA ModelOpt 0.48.0: precisión NVFP4 solo para los expertos enrutados, FP8 para las proyecciones densas y BF16 para la cabeza MTP, preservando la configuración nativa del tokenizador Qwen4 en el nivel superior y dejando los ficheros de compatibilidad en tokenizer-compat/. Además, la tabla de embeddings por capa (n-gram) se ha re-dividido en 128 fragmentos para habilitar el offload a disco en vLLM, lo que permite servir el modelo en entornos con VRAM insuficiente a costa de latencia de E/S.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del Qwen4-35B-A3B base.
- Capacidad de código y matemáticas propia de la familia Qwen4 (sin benchmarks publicados en esta ficha).
- Comportamiento sin rechazo: el proceso de abliteration elimina el entrenamiento de rechazo, por lo que el modelo responde a peticiones que el modelo original declinaría.
- Predicción multi-token mediante la cabeza MTP en BF16, útil para decodificación especulativa.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue en DGX Spark y aceleradores GB10: el esquema NVFP4/FP8 está diseñado para el hardware Blackwell de NVIDIA, por lo que es adecuado para prototipos locales en estaciones GB10 con memoria unificada.
- Servicio con offload de disco en vLLM: los 128 fragmentos de la tabla de embeddings permiten cargar el modelo por partes y servirlo cuando la VRAM no alcanza los 66 GB del repositorio.
- Investigación sobre abliteration: permite estudiar cómo afecta la eliminación del rechazo a las respuestas en tareas sensibles, comparando con el modelo base no abliterated.
- Evaluación de cuantización de precisión mixta: sirve para medir la degradación de calidad al pasar expertos a NVFP4 manteniendo densas en FP8 y MTP en BF16.
- Generación de código en pipelines internos: el tamaño MoE con ~3B activos reduce el coste por token frente a un denso de 35B, lo que lo hace viable para autocompletado y revisión en CI/CD.
- Fine-tuning o destilación sobre una base sin rechazo: útil cuando se necesita un modelo base que no introduzca sesgos de negativa en el dataset de entrenamiento.
- Experimentación con decodificación especulativa: la cabeza MTP en BF16 puede aprovecharse para acelerar la generación en vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 66 GB; con cuantización NVFP4/FP8 se requiere al menos ~66 GB de memoria para carga completa, o menos si se usa offload de disco con los fragmentos de embeddings.
- GPU recomendadas: aceleradores NVIDIA Blackwell (GB10, DGX Spark) por el soporte nativo de NVFP4; también H100/H200 y B200 para FP8.
- GPU de consumo: no cabe en RTX 4090 (24 GB) sin offload agresivo o cuantización adicional a 4 bits, no incluida en esta publicación.
- Despliegue: vLLM (con offload de disco para model-ple-shards.safetensors), TensorRT-LLM y NVIDIA ModelOpt para pipelines de cuantización; llama.cpp y Ollama no están confirmados para NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-huihui-abliterated-GB10-hybrid | 39,9B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | ~35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (original) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al linaje directo porque no se dispone de datos de rendimiento ni de especificaciones de contexto para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El modelo está abliterated: no mantiene entrenamiento de rechazo, por lo que puede generar contenido sensible, dañino o ilegal sin filtros propios; requiere moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- La cuantización NVFP4 en expertos puede degradar la calidad frente al modelo base en BF16; no se han publicado métricas de degradación.
- El offload de disco en vLLM introduce latencia de E/S y requiere almacenamiento rápido (NVMe).
- No se dispone de información sobre idiomas soportados, contexto máximo ni tool calling, lo que limita su uso en aplicaciones que dependan de esas capacidades.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la variante abliterated deben verificarse por separado para cumplir sus términos.
- El autor tiene 0 descargas y 0 likes: no hay validación comunitaria de la calidad de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/US02/Qwen4-35B-A3B-huihui-abliterated-GB10-hybrid
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- NVIDIA ModelOpt: no disponible en la información proporcionada
- Paper o blog del modelo original Qwen4: no disponible en la información proporcionada
