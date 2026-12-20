# Xylolabs/Qwen3.6-27B-NVFP4

## Resumen

Xylolabs/Qwen3.6-27B-NVFP4 es una cuantización mixta de precisión NVFP4 (formato FP4 de NVIDIA) del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs mediante la librería `compressed-tensors` y orientada a inferencia en vLLM sobre GPUs CUDA. El modelo base es un transformer denso de la familia Qwen3.6 con capacidades de imagen-texto (pipeline `image-text-to-text`) y un total de 18.519.880.432 parámetros según los metadatos del Hub, aunque la nomenclatura del modelo indica 27B; esta discrepancia entre el nombre comercial y el recuento real de pesos debe tenerse en cuenta al planificar recursos.

La cuantización emplea un esquema W4A16 con NVFP4 de grupo 16 en los MLP densos y en las capas de atención completa, FP8 en la atención lineal y en `lm_head`, y mantiene en BF16 la torre de visión, el módulo MTP (multi-token prediction), las normalizaciones y los embeddings. El resultado es un repositorio de 21,9 GB que reduce el peso en memoria respecto al BF16 original y permite servir el modelo con `vllm serve` en hardware NVIDIA moderno.

Su relevancia actual radica en que ofrece una alternativa cuantizada de bajo coste computacional para modelos multimodales de la familia Qwen3.6, con métricas de degradación publicadas (KL media de 0,024873 y 94,90 % de acuerdo top-1 frente a la referencia BF16 en H200) y una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención completa y atención lineal (híbrida), torre de visión y módulo MTP; familia Qwen3.6 (tag `qwen3_5`) |
| Parámetros totales | 18.519.880.432 (metadatos del Hub); el nombre del modelo indica 27B |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (W4A16, grupo 16) en MLP densos y atención completa; FP8 en atención lineal y `lm_head`; BF16 en visión, MTP, normas y embeddings |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (21,9 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-27B es un transformer denso multimodal de la familia Qwen3.6 que combina capas de atención completa con capas de atención lineal, una torre de visión para entradas de imagen y un módulo MTP (multi-token prediction) para decodificación especulativa. Esta cuantización no modifica la arquitectura, sino que aplica un esquema de precisión mixta: los bloques de MLP densos y las capas de atención completa se cuantizan a NVFP4 con tamaño de grupo 16 (W4A16), mientras que las capas de atención lineal y la cabeza de salida `lm_head` se mantienen en FP8; la torre de visión, el módulo MTP, las normalizaciones y los embeddings permanecen en BF16 para preservar la calidad en las partes más sensibles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La cuantización se ha validado en NVIDIA H200 comparando la salida frente a una referencia BF16 de PyTorch, con mediciones de divergencia KL y acuerdo top-1 sobre WikiText-2, datos de chat y texto reservado (held-out). El proceso de cuantización se apoya en la librería `compressed-tensors` y está optimizado para el backend CUDA de vLLM.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprensión de imágenes combinada con texto: el modelo base es multimodal y la torre de visión se conserva en BF16.
- Decodificación especulativa mediante el módulo MTP incluido en el modelo base, mantenido en BF16.
- Atención híbrida (completa más lineal) para procesar secuencias largas con menor coste de atención.
- Capacidades multilingües: no disponibles en los metadatos de esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat multimodal en producción: el modelo acepta entradas de imagen y texto y puede desplegarse con `vllm serve Xylolabs/Qwen3.6-27B-NVFP4 --dtype bfloat16`, gestionando conversaciones multi-turno con la torre de visión intacta en BF16.
- Atención al cliente con soporte de imágenes: útil para escenarios donde el usuario adjunta capturas, facturas o fotografías y el modelo debe responder en texto; la cuantización NVFP4 reduce el coste por petición frente al BF16.
- Generación de descripciones y análisis de documentos visuales: extracción de información de imágenes combinada con razonamiento textual, aprovechando el pipeline image-text-to-text.
- Inferencia de bajo coste en GPUs NVIDIA Hopper: el formato NVFP4 está pensado para acelerar la decodificación en hardware con soporte FP4, reduciendo el ancho de banda de memoria respecto a BF16.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de KL y acuerdo top-1 frente a la referencia BF16, lo que permite integrarlo en pipelines de validación de calidad de cuantizaciones propias.
- Despliegue en entornos con restricciones de memoria: con 21,9 GB de pesos, el modelo cabe en GPUs de 24 GB o superiores (según overhead de activaciones y KV cache), facilitando su uso en nodos de una sola GPU.
- Investigación en decodificación especulativa: el módulo MTP en BF16 permite experimentar con técnicas de speculative decoding sobre el modelo cuantizado.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en NVIDIA H200 frente a una referencia BF16 de PyTorch:

| Modo | Tamaño | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Ans (33+7) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 21.864 GB | 0,021517 | 0,023610 | 0,029493 | 0,024873 | 94,90 % | 33/33 + 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores miden la divergencia respecto al modelo BF16, no el rendimiento absoluto en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22 GB solo para pesos (21,864 GB según la model card); hay que añadir activaciones, KV cache y overhead de vLLM, por lo que se recomienda al menos 24 GB para contextos cortos y 40-80 GB para contextos largos o lotes mayores.
- GPU recomendadas: NVIDIA H200 (hardware de referencia para las mediciones de precisión) y GPUs Hopper/Blackwell con soporte nativo de FP4. El formato NVFP4 requiere hardware con instrucciones FP4 para aprovechar la aceleración; en GPUs sin soporte FP4 la cuantización puede no ofrecer ventajas de velocidad.
- GPU de consumo: cabe en tarjetas de 24 GB (por ejemplo, RTX 4090) en cuanto a pesos, aunque el rendimiento NVFP4 depende del soporte de hardware; en arquitecturas anteriores el modelo puede cargarse pero sin la aceleración esperada.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Qwen3.6-27B-NVFP4 --dtype bfloat16`), backend CUDA con `compressed-tensors`. El autor publica formatos alternativos: GGUF, MLX en 8/6/4/3 bits y Tenstorrent Tensix.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-NVFP4 | 18,52 B (metadatos) | No disponible | NVFP4/FP8/BF16 (`compressed-tensors`) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-27B (base) | No disponible en esta ficha | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.6-27B-GGUF | No disponible | No disponible | GGUF | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.6-27B-MLX-8bit | No disponible | No disponible | MLX 8 bits | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor; no se dispone de datos de modelos de otros fabricantes con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce degradación respecto al BF16: la KL media medida es 0,024873 y el acuerdo top-1 es 94,90 %, lo que implica aproximadamente un 5 % de divergencia en la predicción del siguiente token.
- El formato NVFP4 está optimizado para GPUs NVIDIA con soporte FP4; en hardware sin esa capacidad el rendimiento puede no ser el esperado y la compatibilidad depende de vLLM y `compressed-tensors`.
- La discrepancia entre el nombre del modelo (27B) y el recuento real de parámetros en los metadatos (18,52 B) debe verificarse antes de dimensionar hardware.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos de esta cuantización.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los archivos LICENSE y NOTICE del repositorio y las condiciones del modelo base Qwen/Qwen3.6-27B.
- El repositorio tiene pocas descargas (111) y ningún like en el momento de la consulta, por lo que la validación comunitaria es limitada.
- No se han publicado resultados de benchmarks estándar de tareas (MMLU, HumanEval, GSM8K) para esta cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- GGUF: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Metodología de benchmarks: https://huggingface.co/Xylolabs/Qwen3.6-27B-NVFP4/blob/main/BENCHMARKS.md
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
