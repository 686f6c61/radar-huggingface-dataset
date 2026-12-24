# Xylolabs/gemma-4-E2B-NVFP4

## Resumen

gemma-4-E2B-NVFP4 es una cuantización NVFP4 (W4A16) del modelo multimodal google/gemma-4-E2B, publicada por Xylolabs sobre la revisión fijada 433813a66963 del modelo base. Emplea el formato ModelOpt NVFP4 con pesos de 4 bits y activaciones en 16 bits, cuantizados con OBS/GPTQ en grupos de 16 pesos, manteniendo en BF16 las proyecciones de atención, los pesos de visión y el proyector. El resultado ocupa 7,97 GB, una reducción sustancial frente a los 8,0 GB del repositorio publicado y frente a los pesos en BF16 del modelo original.

El propósito de esta variante es habilitar el despliegue de un modelo image-text-to-text de la familia Gemma 4 con requisitos de memoria reducidos y mínima pérdida de precisión: frente a BF16, la divergencia KL media es de 0,03372 y la concordancia top-1 es del 92,00% sobre 160 bloques de 512 tokens (80 de WikiText-2, 40 de chat y 40 held-out). La perplejidad servida en vLLM pasa de 12,5/11,9 (BF16) a 12,8/12,4 (NVFP4) tanto en NVIDIA H200 como en DGX Spark.

Es relevante ahora porque permite servir el modelo con la cuantización nativa de vLLM (`modelopt_fp4`) en una única GPU H200 o en un dispositivo DGX Spark, con una ventana de contexto de 32 768 tokens según el comando de referencia del autor. La licencia declarada en el repositorio es Apache-2.0, heredada de la revisión fijada del upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E2B; arquitectura no detallada en la información proporcionada) |
| Parámetros totales | no disponible (el alcance del recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32 768 tokens (según el comando de referencia con `--max-model-len 32768`) |
| Tipos de cuantización | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits), grupos de 16 pesos, OBS/GPTQ; proyecciones de atención, pesos de visión y proyector en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4); tamaño de pesos 7,97 GB |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base en la información disponible. Esta publicación es una cuantización de google/gemma-4-E2B en la revisión 433813a669639fd7eaa83155828e9000ed357d53: los pesos se han cuantizado con OBS/GPTQ en grupos de 16 pesos a formato ModelOpt NVFP4 (W4A16), conservando en BF16 las proyecciones de atención y todo el módulo de visión y su proyector. El pipeline declarado es text-generation e image-text-to-text, lo que confirma que el modelo base es multimodal entrada de imagen/texto y salida de texto.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO. En el plano técnico, la innovación destacable es el esquema de cuantización NVFP4 con activaciones en 16 bits, que permite servir los pesos en vLLM 0.35.0 mediante `--quantization modelopt_fp4` en una sola GPU H200 o en DGX Spark, con métricas de degradación documentadas (KL media de 0,03372, top-1 del 92,00% frente a BF16).

## Capacidades

- Generación de texto con contexto de hasta 32 768 tokens según la configuración de referencia.
- Comprensión imagen-texto (pipeline image-text-to-text): acepta imágenes como entrada y genera texto.
- Capacidad multimodal limitada por el hecho de que los pesos de visión y el proyector permanecen en BF16.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; no se documentan idiomas soportados.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.
- Compatible con endpoints (tag `endpoints_compatible`) y con la librería transformers.

## Casos de uso

- Despliegue en producción con vLLM: el formato ModelOpt NVFP4 se sirve directamente con `--quantization modelopt_fp4` en vLLM 0.35.0, por lo que encaja en infraestructuras estándar de inferencia de alto rendimiento sin conversión adicional.
- Servicio en una única GPU H200: el modelo completo ocupa 7,97 GB de pesos y arranca en un solo NVIDIA H200 según el comando del autor, lo que simplifica el aprovisionamiento frente a configuraciones multi-GPU.
- Inferencia en dispositivos DGX Spark: el autor publica métricas específicas para DGX Spark con la misma perplejidad que en H200 (12,8 WikiText-2 y 12,4 held-out), lo que lo hace adecuado para entornos de desarrollo o edge con memoria limitada.
- Procesamiento de documentos con imágenes: al ser un modelo image-text-to-text con 32 768 tokens de contexto, puede extraer y resumir texto de capturas, escaneos o diagramas en flujos de análisis documental.
- Asistentes de chat de contexto largo: las métricas de KL en bloques de chat (0,03186) indican que la cuantización apenas degrada la distribución de salida en conversación, útil para atención al cliente multi-turno dentro de los 32K tokens.
- Evaluación comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md, accuracy-by-size.csv y gráficas de KL y top-1 por tamaño de archivo, lo que permite usar esta variante como referencia para estudiar el compromiso entre tamaño y precisión.
- Pipelines de CI/CD para tareas de visión-lenguaje: la compatibilidad con transformers y endpoints facilita integrar el modelo en pruebas automatizadas de calidad de descripciones o clasificación de imágenes.

## Benchmarks y rendimiento

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 7,97 GB | 0,03245 | 0,03186 | 0,03686 | 0,03372 | 92,00% |

KL y top-1 medidos frente a BF16 sobre 80 bloques de WikiText-2, 40 de chat y 40 held-out de 512 tokens, en las posiciones 256 a 510 de cada bloque.

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 12,8 | 12,4 |
| BF16, NVIDIA H200 | - | 12,5 | 11,9 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 12,8 | 12,4 |
| BF16, NVIDIA DGX Spark | - | 12,5 | 11,9 |

Nota del autor: este archivo redondea solo los pesos. Con activaciones también en 4 bits, la perplejidad en DGX Spark fue de 13,6 y 13,2 en lugar de 12,8 y 12,4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 7,97 GB; con caché KV y overhead de ejecución, el despliegue de referencia se ha validado en una única NVIDIA H200 y en NVIDIA DGX Spark con `--max-model-len 32768`.
- GPU recomendadas: NVIDIA H200 (validada) y NVIDIA DGX Spark (validada); otras GPU con soporte NVFP4 no están documentadas en la información proporcionada.
- GPU de consumo: no disponible; no se documenta compatibilidad con RTX 4090 ni con GPU consumer, y NVFP4 requiere hardware con soporte FP4 nativo.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4` (comando oficial del autor). No se documentan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; el autor solo publica métricas de calidad (KL, top-1 y perplejidad), no de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-NVFP4 | no disponible (pesos de 7,97 GB, NVFP4 W4A16) | 32 768 tokens | KL media 0,03372; top-1 92,00%; perplejidad WT-2 12,8 | apache-2.0 | Hugging Face, vLLM |
| google/gemma-4-E2B (BF16) | no disponible | no disponible en esta ficha | perplejidad WT-2 12,5; held-out 11,9 | apache-2.0 (según revisión fijada) | Hugging Face |
| Otras cuantizaciones de gemma-4-E2B (4-bit con activaciones FP4) | no disponible | no disponible | perplejidad DGX Spark 13,6 / 13,2 | no disponible | no disponible |

La comparativa se limita al modelo base y a la variante con activaciones en 4 bits citada en la model card; no hay datos de modelos de terceros de la misma categoría en la información disponible.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL media de 0,03372 y concordancia top-1 del 92,00% frente al BF16, con incremento de perplejidad de 12,5 a 12,8 en WikiText-2 y de 11,9 a 12,4 en held-out.
- Con activaciones en 4 bits además de pesos, la perplejidad empeora a 13,6/13,2 en DGX Spark; el autor recomienda redondear solo los pesos en este artefacto.
- No se documentan idiomas soportados; no se puede asumir cobertura multilingüe más allá de lo que declare el modelo base.
- No hay información sobre sesgos, riesgo de alucinación ni evaluaciones de seguridad específicas para esta variante.
- El soporte hardware está validado únicamente en NVIDIA H200 y DGX Spark con vLLM 0.35.0; en otras GPU el formato NVFP4 puede no ser ejecutable.
- El tamaño de parámetros no está verificado y no debe inferirse del tamaño del repositorio (8,0 GB).
- No se documentan capacidades de tool calling, agentes ni modo thinking; no deben asumirse en producción sin verificación previa.
- La licencia Apache-2.0 se hereda de la revisión fijada del upstream; conviene revisar las condiciones del modelo base google/gemma-4-E2B antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4
- Modelo base google/gemma-4-E2B (revisión fijada): https://huggingface.co/google/gemma-4-E2B/tree/433813a669639fd7eaa83155828e9000ed357d53
- Model card del modelo base: https://huggingface.co/google/gemma-4-E2B/blob/433813a669639fd7eaa83155828e9000ed357d53/README.md
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de assets y herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks brutos: https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4/blob/main/BENCHMARKS.md
- Precisión por tamaño: https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4/blob/main/accuracy-by-size.csv
- Gráfica de KL media: https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de top-1: https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4/resolve/main/accuracy-top1-dark.png
