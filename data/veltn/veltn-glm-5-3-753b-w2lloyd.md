# Veltn/VELTN-GLM-5.3-753B-W2Lloyd

## Resumen

VELTN-GLM-5.3-753B-W2Lloyd es una cuantización agresiva del modelo base zai-org/GLM-5.3, un transformer de mezcla de expertos (MoE) disperso con 753.000 millones de parámetros totales y 40.000 millones activos, ventana de contexto de 1 millón de tokens y arquitectura glm_moe_dsa. El autor de la cuantización es Veltn, que aplica su motor propietario VELTN W2-Lloyd ULTRA, una compresión adaptativa de precisión mixta sin calibración, para reducir el peso de 1,51 TB en BF16 (755,7 GB en FP8) hasta 207,55 GB, lo que supone una reducción del 86,2 % frente a BF16 y del 72,5 % frente a FP8.

El repositorio se publica en formato de shards `.npz` (141 shards) con un manifiesto de integridad y un cargador mínimo en Python (`veltn_loader.py`), en lugar de safetensors o GGUF estándar. La relevancia de esta ficha radica en que permite evaluar si una compresión de este nivel, que declara una fidelidad de pesos del 95,2 % en coseno, es viable para despliegues de modelos de frontera en infraestructura limitada, y en qué condiciones técnicas y legales puede usarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE (glm_moe_dsa) |
| Parametros totales | 753B |
| Parametros activos | 40B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VELTN W2-Lloyd ULTRA (precisión mixta adaptativa propietaria); el modelo base se distribuye en FP8 y BF16 |
| Idiomas soportados | en, zh (el model card declara también fa, pero los metadatos de Hugging Face solo listan en y zh) |
| Licencia | other (GLM-5.3 License, incluida en el repositorio) |
| Formato de pesos | Shards `.npz` (141 shards) con manifiesto `veltn_manifest.json`; exportación a safetensors mediante el cargador |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos disperso (`glm_moe_dsa`) con 753.000 millones de parámetros totales y 40.000 millones activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamaño. El modelo base, zai-org/GLM-5.3, soporta una ventana de contexto de 1 millón de tokens y está orientado a generación de texto y razonamiento de largo alcance.

La cuantización aplicada por Veltn, denominada W2-Lloyd ULTRA, se describe como una compresión adaptativa de precisión mixta con protección de valores atípicos y sensibilidad por tensor, recuperación de error residual integrada y guardrails automáticos de calidad por tensor. El autor afirma que el proceso es data-free (sin conjunto de calibración), lo que evita el sobreajuste al dataset de calibración típico de AWQ o GPTQ. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino, con soporte declarado también de farsi en el model card.
- Razonamiento de largo alcance gracias a la ventana de contexto de 1 millón de tokens.
- Arquitectura MoE con 40B parámetros activos, lo que reduce el coste computacional por token frente a modelos densos equivalentes.
- Capacidad de exportación a PyTorch FP16 y a safetensors mediante el cargador `veltn_loader.py`.
- No se documentan capacidades de visión, audio, tool calling, function calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros completos, expedientes legales o bases de código enteras en una sola pasada, algo inviable en modelos con ventanas de 32K o 128K.
- Investigación sobre cuantización extrema: el repositorio sirve como banco de pruebas para estudiar el impacto de una compresión de 2 bits adaptativa sobre la fidelidad de un modelo de 753B, comparando la métrica de coseno declarada (95,2 %) con evaluaciones aguas abajo.
- Despliegue en infraestructura con memoria limitada: los 207,55 GB permiten cargar el modelo en un nodo con 8 GPU de 48 GB o 4 GPU de 80 GB, frente a los 1,5 TB que exigiría la versión BF16.
- Generación de texto bilingüe inglés-chino: el modelo base está optimizado para ambos idiomas, útil en pipelines de traducción, resumen o atención al cliente en mercados asiáticos.
- Evaluación de licencias y cumplimiento: el repositorio incluye la licencia GLM-5.3 verbatim, lo que permite a los equipos legales revisar las condiciones antes de integrar el modelo en productos comerciales.
- Reproducción de experimentos de compresión: el manifiesto de integridad y los 141 shards permiten verificar la reconstrucción bit a bit de los pesos y auditar la metodología del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model card solo declara una fidelidad de pesos del 95,20 % (coseno 0,9520) frente al modelo base, sin métricas de MMLU, HumanEval, GSM8K ni evaluaciones aguas abajo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 207,55 GB (193,29 GiB) en disco; en memoria, la carga completa requiere al menos ~208 GB de VRAM o RAM más el overhead de activaciones y KV cache, que con 1M de contexto puede ser considerable.
- GPU recomendadas: nodos con 4× H100 80GB (320 GB) o 8× A100 40GB (320 GB) para carga completa; con 8× RTX 4090 24GB (192 GB) no cabe el modelo completo sin offloading a RAM.
- Consumer GPU: no cabe en una sola GPU de consumo; requeriría offloading masivo a RAM del sistema o disco, con latencia muy alta.
- Opciones de despliegue: el autor distribuye un cargador propio (`veltn_loader.py`) que reconstruye shards a PyTorch FP16 o safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El runtime VELTN-BioMind de alto rendimiento está en Private Preview / Coming Soon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELTN-GLM-5.3-753B-W2Lloyd | 753B total / 40B activos | 1M | 207,55 GB | GLM-5.3 License | Hugging Face (636 descargas) |
| zai-org/GLM-5.3 (base, FP8) | 753B total / 40B activos | 1M | 755,7 GB | GLM-5.3 License | Hugging Face |
| zai-org/GLM-5.3 (base, BF16) | 753B total / 40B activos | 1M | 1.506 GB | GLM-5.3 License | Hugging Face |
| VELTN-K3-2.8T-W2Lloyd | 2,8T total / 104B activos | no disponible | ~754 GB | no disponible | Hugging Face |
| VELTN-Qwen3.5-397B-A17B-W2Lloyd | 397B total / 17B activos | no disponible | ~122 GB | no disponible | Hugging Face |

La comparativa directa con cuantizaciones estándar (AWQ, GPTQ, Q2_K) no está disponible con métricas verificables; el model card solo aporta estimaciones del propio autor.

## Limitaciones y advertencias

- La compresión a 2 bits adaptativos implica una pérdida de fidelidad no cuantificada en tareas aguas abajo; el 95,2 % de coseno declarado no garantiza un rendimiento equivalente en razonamiento o código.
- El formato `.npz` con cargador propietario no es compatible con los ecosistemas estándar (transformers, vLLM, llama.cpp); la integración en producción exige trabajo adicional de conversión.
- El runtime VELTN-BioMind de alto rendimiento no está disponible públicamente (Private Preview / Coming Soon), por lo que el rendimiento real de inferencia no puede verificarse.
- La licencia GLM-5.3 License debe revisarse antes de cualquier uso comercial; el repositorio la incluye verbatim pero no se resume en la información disponible.
- El model card declara farsi como idioma soportado, pero los metadatos de Hugging Face solo listan inglés y chino; existe una discrepancia que conviene verificar.
- Riesgo de alucinación propio de los modelos de lenguaje de gran escala, no mitigado por la cuantización.
- El autor no publica datos de entrenamiento, composición del dataset ni metodología de evaluación, lo que limita la reproducibilidad.
- La reducción de tamaño declarada (86,2 % frente a BF16) se mide solo en almacenamiento; el impacto en calidad no está cuantificado con benchmarks públicos.

## Enlaces

- Hugging Face: https://huggingface.co/Veltn/VELTN-GLM-5.3-753B-W2Lloyd
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- VELTN-K3-2.8T-W2Lloyd: https://huggingface.co/Veltn/VELTN-K3-2.8T-W2Lloyd
- VELTN-Qwen4-35B-A3B-W2Lloyd: https://huggingface.co/Veltn/VELTN-Qwen4-35B-A3B-W2Lloyd
- VELTN-Qwen3.5-397B-A17B-W2Lloyd: https://huggingface.co/Veltn/VELTN-Qwen3.5-397B-A17B-W2Lloyd
- VELTN-Qwen3.8-2.4T-A95B-W2Lloyd: https://huggingface.co/Veltn/VELTN-Qwen3.8-2.4T-A95B-W2Lloyd
- VELTN-K3.1-Pro-2.8T-W2Lloyd: https://huggingface.co/Veltn/VELTN-K3.1-Pro-2.8T-W2Lloyd
