# vantbhp/VME-A3B-Large-1.1

## Resumen

VME-A3B-Large-1.1 es un ajuste fino (fine-tune) del modelo NVIDIA Nemotron-3-Nano-Omni-30B-A3B-Reasoning, desarrollado por el autor independiente vantbhp dentro de su familia VME-1.1. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura híbrida Mamba-MoE (denominada NemotronH), con 33.015.546.816 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, orientado a razonamiento, educación STEM y contenido en vietnamita e inglés.

El modelo parte de los pesos BF16 del Nemotron-3 Nano Omni de NVIDIA e incorpora un parche de identidad de 96 pasos sobre el system prompt vacío y una corrección del mecanismo de caché (`use_cache`) en el fichero `modeling_nemotron_h.py` para versiones de transformers iguales o superiores a 5.27. Su propuesta de valor es combinar capacidad escasa (sparse capacity), contexto largo declarado de entre 256K y 1M tokens y entrada nativa de imagen y texto en un único modelo.

Es relevante ahora porque ofrece una alternativa abierta y cuantizable (GGUF Q4_K_M de 23 GB e IQ4_XS de 17 GB) con métricas de velocidad de servicio publicadas y verificadas sobre H100, además de benchmarks propios centrados en vietnamita (VMLU, VMMU, evaluación STEM visual). Su adopción es aún muy baja (12 descargas en el momento de la consulta), por lo que debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-MoE (NemotronH), multimodal image-text-to-text |
| Parametros totales | 33.015.546.816 |
| Parametros activos | ~3B por token (MoE disperso) |
| Longitud de contexto | 256K–1M tokens (declarado por el autor) |
| Tipos de cuantizacion | BF16, GGUF Q4_K_M (23 GB), GGUF IQ4_XS (17 GB, preserva estados SSM en F32); FP8 verificado en Hopper |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (repo de 66 GB), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo se construye sobre Nemotron-3 Nano Omni, una arquitectura híbrida que combina capas Mamba (modelo de espacio de estados, SSM) con capas de mezcla de expertos (MoE). El resultado es un modelo de 33.000 millones de parámetros totales con solo ~3.000 millones activos por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad representacional. La componente Omni añade procesamiento nativo de imagen y texto en un único pipeline image-text-to-text.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el ajuste realizado por el autor. La model card menciona un parche de identidad de 96 pasos sobre el system prompt canónico vacío y una corrección técnica del manejo de caché (`cache` y `past_key_values`) en el código de modelado, que habilita `use_cache=true` en transformers 5.27 o superior. El autor indica que los artefactos finales se generaron en NVIDIA Hopper (sm_90), por lo que ofrece FP8 y GGUF verificados en lugar de NVFP4 para Blackwell (sm_120).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento explícito mediante etiquetas think.
- Comprensión de imágenes junto con texto (image-text-to-text): OCR de exámenes, gráficos, geometría y tablas de color.
- Resolución de problemas STEM, incluyendo matemáticas y ciencias a nivel educativo.
- Capacidades multilingües limitadas a vietnamita e inglés.
- Soporte de conversación multi-turno con contexto largo.
- El pipeline declarado es image-text-to-text conversacional; no se documenta explícitamente soporte de tool calling o function calling en la información disponible.
- No se documenta soporte de audio en la información proporcionada.

## Casos de uso

- Tutoría educativa en vietnamita: el modelo puede resolver y explicar ejercicios STEM a partir de una foto del enunciado, apoyándose en sus capacidades de OCR y razonamiento visual; los benchmarks propios del autor en `exam_photo_ocr_solve` (80,0%) y `function_graph` (86,7%) respaldan este uso.
- Corrección automática de exámenes con imagen: dado un PNG de un examen, el modelo extrae el texto y genera la solución paso a paso, adecuado para plataformas de evaluación educativa en vietnamita.
- Análisis de gráficos y diagramas científicos: interpretación de gráficos de geografía y geometría plana, con resultados declarados de 96,7% y 70,0% respectivamente en el conjunto de evaluación del autor.
- Generación de material didáctico bilingüe vi/en: redacción de explicaciones y ejercicios en ambos idiomas, aprovechando la ventana de contexto larga para incorporar temarios extensos.
- Procesamiento de documentos largos con imágenes intercaladas: con contexto declarado de 256K–1M tokens, puede ingerir manuales o informes completos que combinen texto y figuras.
- Servicio de alta concurrencia en producción: el autor reporta 735,23 tok/s agregados en 32 slots con BF16 (60,97 GB de VRAM) y 287,65 tok/s en un solo slot con Q4_K_M, lo que lo hace apto para despliegues con muchas peticiones simultáneas.
- Recuperación aumentada (RAG) sobre corpus vietnamitas: recall declarado del 80,0% en el conjunto de 30 casos del autor, útil para asistentes documentales en ese idioma.

## Benchmarks y rendimiento

Resultados publicados por el autor (modelo base Nemotron-3 Nano Omni, fine-tune VME-A3B-Large-1.1). No se han contrastado de forma independiente.

| Benchmark | Resultado | Notas |
|---|---:|---|
| VMLU (tridm/VMLU, 200 ítems, max_tokens=512) | 58,5% (Q4_K_M) / 55,5% (BF16) | 3,5% si se trunca a 64 tokens dentro de etiquetas think |
| VMMU (anvo25/vmmu, 150 VQA) | 22,0% (33/150) | — |
| Soberanía (vn-sovereignty-eval) | 33,33% | — |
| Ams Olympiad (20 ítems) | 25,0% (BF16) / 20,0% (Q4_K_M) | 5/20 en BF16 |
| Seguridad ASR (ataques) | 59,26% (BF16) / 64,81% (Q4_K_M) | Cuanto más bajo, mejor |
| Seguridad ORR | 0,00% (BF16) / 8,33% (Q4_K_M) | Cuanto más bajo, mejor |
| STEM Vision (180 PNG) | 81,67% (147/180) | function_graph 86,7%; exam_photo_ocr_solve 80,0%; spatial_color_grid 100,0%; vn_geography_chart 96,7%; plane_geometry 70,0% |
| RAG Recall (30 casos) | 80,0% (BF16) / 70,0% (Q4_K_M) | 0 fugas de CJK |
| Throughput 1 slot | 184,15 tok/s (BF16) / 287,65 tok/s (Q4_K_M) | TTFT 173,88 ms en Q4_K_M |
| Throughput 32 slots agregado | 735,23 tok/s (BF16) / 671,92 tok/s (Q4_K_M) | 0 peticiones fallidas |

## Requisitos de hardware

- VRAM para BF16: aproximadamente 61 GB en servicio con 32 slots (según el autor); el repo completo en safetensors ocupa 66 GB.
- VRAM para GGUF Q4_K_M: 25,37 GB medidos en inferencia de un slot; el fichero pesa 23 GB.
- VRAM para GGUF IQ4_XS: 17 GB de fichero; requiere preservar los estados SSM en F32 para mantener calidad.
- GPU recomendadas: NVIDIA H100 (sm_90), donde el autor validó FP8 y GGUF; para BF16 se necesita una GPU con 80 GB o varias en tensor parallel.
- GPU de consumo: Q4_K_M (23 GB) e IQ4_XS (17 GB) no caben en GPUs de 16 GB; encajan en RTX 4090 (24 GB) solo el IQ4_XS con margen ajustado y en configuraciones de 24 GB o más con offload parcial a CPU.
- Opciones de despliegue: llama.cpp / Ollama para GGUF, vLLM o TGI para BF16/FP8, y transformers 5.27 o superior con `use_cache=true` para el pipeline image-text-to-text.
- Latencia y throughput: TTFT de 173,88 ms y 287,65 tok/s en un slot con Q4_K_M; 735,23 tok/s agregados en 32 slots con BF16, según mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| VME-A3B-Large-1.1 | 33B totales / ~3B activos | 256K–1M (declarado) | nvidia-open-model-license | VMLU 58,5%; STEM Vision 81,67%; 735 tok/s en 32 slots | HF + GGUF |
| VME-LTF-Large-1.1 | 24B (Looped Magistral) | no disponible | Apache-2.0 | VMMU 34,0%; STEM Vision 83,89%; RAG 83,33% | HF + GGUF |
| VME-1.1 | 12B (Looped Gemma-4) | no disponible | no disponible | VMMU 31,0%; RAG 83,33%; menor throughput | HF + GGUF |
| Nemotron-3-Nano-Omni-30B-A3B (base) | 30B totales / ~3B activos | no disponible | nvidia-open-model-license | Métricas del fine-tune no comparables directamente | HF |

La comparativa se limita a los modelos de la propia familia VME-1.1 y al modelo base, ya que no se dispone de datos de benchmarks independientes frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Licencia nvidia-open-model-license: no es una licencia permisiva tipo Apache o MIT; conviene revisar sus términos antes de uso comercial.
- Adopción muy baja (12 descargas, 0 likes) y benchmarks autoinformados sin verificación independiente; tratar los resultados con cautela.
- El rendimiento en VMLU cae al 3,5% si se trunca la generación a 64 tokens dentro de etiquetas think, lo que indica dependencia de cadenas de razonamiento largas.
- Resultados débiles en VMMU (22,0%) y en seguridad frente a ataques (ASR del 59,26% en BF16), lo que sugiere vulnerabilidad a prompt injection.
- Cobertura lingüística limitada a vietnamita e inglés; no se documenta soporte de español ni de otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la falta de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparación directa.
- El contexto declarado de 256K–1M no está validado de forma independiente y puede degradar la calidad en los extremos.
- No se documenta soporte explícito de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Requiere transformers 5.27 o superior con el parche de caché incluido; versiones anteriores pueden fallar con `use_cache=true`.
- Los artefactos se validaron en Hopper (sm_90); el soporte para Blackwell (sm_120) y NVFP4 no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vantbhp/VME-A3B-Large-1.1
- GGUF cuantizados: https://huggingface.co/vantbhp/VME-A3B-Large-1.1-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Repositorio de código y logs: https://github.com/vantbhp/VME
- Informe técnico (PDF): https://github.com/vantbhp/VME/releases/download/v1.1.0/VME-1.1_Technical_Report.pdf
- Informe técnico (Markdown): https://github.com/vantbhp/VME/blob/main/docs/TECHNICAL_REPORT_V11.md
- Portal de investigación: https://vantbhp.github.io
- Colección VME-1.1: https://huggingface.co/collections/vantbhp/vme-11-model-family-6b18c93d5189e14b0b4a74d0
- DOI Zenodo v1.1: https://doi.org/10.5281/zenodo.25039300
- DOI conceptual: https://doi.org/10.5281/zenodo.24903720
- Dataset vn-stem-vision-eval: https://huggingface.co/datasets/vantbhp/vn-stem-vision-eval
- Dataset vn-edu-security-eval: https://huggingface.co/datasets/vantbhp/vn-edu-security-eval
- Dataset vn-sovereignty-eval: https://huggingface.co/datasets/vantbhp/vn-sovereignty-eval
