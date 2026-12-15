# shankuriakose/qwen25-7b_gptq_w8a16_multi

## Resumen

`shankuriakose/qwen25-7b_gptq_w8a16_multi` es una cuantización weight-only GPTQ W8A16 del modelo base Qwen/Qwen2.5-7B-Instruct, publicada por el usuario shankuriakose. Se trata de un artefacto de investigación cuyo objetivo es estudiar si la cuantización afecta de forma distinta a entradas con code-switching hindi-inglés frente a hindi monolingüe. La calibración se realizó con texto multilingüe general de inglés, hindi, bengalí y suajili en proporciones iguales.

El modelo conserva la arquitectura y las capacidades del Qwen2.5-7B-Instruct original, pero con los pesos de las capas lineales cuantizados a 8 bits y las activaciones en 16 bits, lo que reduce el tamaño del repositorio a 8,8 GB. La model card indica explícitamente que no está ajustado ni evaluado para uso en producción, por lo que debe considerarse un recurso experimental para investigar el impacto de la cuantización en escenarios multilingües.

Su relevancia radica en que proporciona un punto de comparación reproducible dentro de una rejilla de experimentos sobre cuantización y code-switching, un área poco cubierta en la literatura de compresión de modelos. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | GPTQ weight-only W8A16 (pesos 8 bits, activaciones 16 bits), esquema `compressed-tensors` |
| Idiomas soportados | No disponibles en los metadatos; la calibración usó inglés, hindi, bengalí y suajili |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen2.5-7B-Instruct, un transformer decoder-only denso. La cuantización se realizó con `llm-compressor` (versión 0.14.0.1) mediante el modificador `GPTQModifier` en esquema W8A16: los pesos de las capas `Linear` se cuantizan a 8 bits y las activaciones permanecen en 16 bits, excluyendo `lm_head` de la cuantización. La calibración empleó 512 muestras de hasta 2048 tokens cada una, extraídas de texto multilingüe general con partes iguales de inglés, hindi, bengalí y suajili. El modelo se cargó en `torch.bfloat16` durante el proceso.

No se realizó ningún ajuste adicional ni RLHF/DPO específico sobre este artefacto; las capacidades de instrucción provienen íntegramente del modelo base. La innovación técnica del repositorio no está en la arquitectura sino en la condición de calibración multilingüe, diseñada para comparar el efecto de la cuantización sobre entradas con code-switching hindi-inglés frente a hindi monolingüe. Las versiones de librerías documentadas son transformers 5.17.0, torch 2.13.0, compressed-tensors 0.19.0, datasets 5.2.0 y accelerate 1.15.0.

## Capacidades

- Generación de texto en el estilo instructivo heredado de Qwen2.5-7B-Instruct.
- Razonamiento y matemáticas básicas, sujetas a la degradación potencial introducida por la cuantización W8A16.
- Generación de código, heredada del modelo base.
- Soporte de tool calling / function calling, heredado del modelo base.
- Capacidades multilingües: el modelo base soporta múltiples idiomas; la calibración de esta cuantización incluyó inglés, hindi, bengalí y suajili.
- Manejo de entradas con code-switching hindi-inglés, objeto de estudio del artefacto.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking) en la información disponible.

## Casos de uso

- Investigación sobre cuantización y multilingüismo: comparar el rendimiento de este modelo frente al Qwen2.5-7B-Instruct sin cuantizar en tareas de hindi monolingüe y code-switching hindi-inglés, usando la misma condición de calibración para aislar el efecto de la compresión.
- Evaluación reproducible de pipelines de compresión: servir como celda de referencia en una rejilla experimental con `llm-compressor` y `compressed-tensors`, permitiendo reproducir la receta documentada (512 muestras × 2048 tokens, calibración multilingüe).
- Despliegue ligero en entornos con VRAM limitada: al reducir el tamaño del repositorio a 8,8 GB, puede cargarse en GPUs de gama consumer con suficiente memoria para inferencia en bfloat16/float16.
- Servicio de inferencia con vLLM: la model card proporciona un ejemplo mínimo de carga con `vllm.LLM`, adecuado para probar el modelo en un endpoint compatible con text-generation-inference.
- Estudio de degradación por cuantización en idiomas de bajos recursos: analizar cómo afecta W8A16 a idiomas como bengalí y suajili incluidos en la calibración, comparando con la versión original.
- Prototipado de asistentes conversacionales multilingües en fase de experimentación, siempre que se acepte que el artefacto no está evaluado para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el tamaño del repositorio es de 8,8 GB en safetensors, lo que da una cota inferior aproximada para cargar los pesos, a la que hay que sumar el overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repositorio, es plausible su despliegue en GPUs con al menos 16 GB de VRAM, aunque no hay confirmación del autor.
- Cabe en GPU consumer: no confirmado; el tamaño de pesos (8,8 GB) sugiere compatibilidad con GPUs de 16 GB o más, pero no se documenta.
- Opciones de despliegue: vLLM (ejemplo incluido en la model card), transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shankuriakose/qwen25-7b_gptq_w8a16_multi | No disponible (base 7B) | No disponible | GPTQ W8A16 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-7B-Instruct | 7B (aprox., según nombre del modelo base) | No disponible en la información proporcionada | Sin cuantizar (bf16) | Apache 2.0 | Hugging Face (modelo base oficial) |
| Otras cuantizaciones W8A16 de Qwen2.5-7B-Instruct | No disponible | No disponible | GPTQ W8A16 | Apache 2.0 | No disponible en la información proporcionada |

## Limitaciones y advertencias

- La model card declara explícitamente que es un artefacto de investigación, no ajustado ni evaluado para uso en producción.
- No se han publicado benchmarks ni evaluaciones de calidad; se desconoce la degradación real frente al modelo base.
- La cuantización W8A16 puede introducir pérdida de precisión en tareas sensibles (razonamiento, matemáticas, código), aunque no está cuantificada.
- La calibración multilingüe con partes iguales de inglés, hindi, bengalí y suajili puede no representar la distribución de uso real de un asistente general.
- Sesgos conocidos: no documentados en la información disponible; hereda los posibles sesgos del modelo base Qwen2.5-7B-Instruct.
- Riesgo de alucinación: no evaluado en este artefacto; se asume el del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no garantiza idoneidad para producción.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por la comunidad.
- No se documentan idiomas soportados oficialmente en los metadatos, solo los usados en la calibración.

## Enlaces

- Hugging Face: https://huggingface.co/shankuriakose/qwen25-7b_gptq_w8a16_multi
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
