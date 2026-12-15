# RedHatAI/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una versión cuantizada del modelo multimodal Qwen4-35B-A3B, desarrollada por RedHatAI (Red Hat) y publicada el 11 de diciembre de 2026. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, diseñado para tareas de imagen-texto-a-texto (entrada de texto, imagen y vídeo; salida de texto). La cuantización emplea NVFP4 para los pesos y activaciones de los expertos enrutados y FP8 dinámico para el resto de capas lineales elegibles, lo que reduce el almacenamiento del checkpoint y los requisitos de memoria en inferencia.

La relevancia de esta versión radica en su optimización específica para GPUs NVIDIA Blackwell, donde NVFP4 permite acelerar la inferencia manteniendo una recuperación media de precisión del 103,97 % respecto al modelo base en BF16 según las cuatro tareas evaluadas (GPQA Diamond, MMLU 5-shot, SWE-bench Verified y DeepSWE 1.1). El modelo se distribuye bajo licencia Apache 2.0 y está pensado para servirse con vLLM, incluyendo soporte de decodificación especulativa mediante MTP (Multi-Token Prediction) con tres tokens especulativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE multimodal, transformer) |
| Parametros totales | 35B (según nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones de expertos enrutados), FP8 dinámico (resto de capas lineales y proyecciones de expertos enrutados MTP), BF16 (resto de pesos MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4MoeForConditionalGeneration, un transformer con mezcla de expertos (MoE) que procesa entradas multimodales (texto, imagen y vídeo) y genera texto. Los expertos enrutados del modelo de lenguaje se cuantizan en NVFP4, mientras que las capas lineales restantes elegibles usan cuantización dinámica FP8. En la capa MTP (Multi-Token Prediction), las proyecciones de los expertos enrutados emplean FP8 dinámico y el resto de pesos MTP permanecen en BF16. Esta combinación reduce el tamaño del checkpoint y la memoria de inferencia sin degradar significativamente la precisión.

La cuantización se realizó con LLM Compressor mediante calibración GPTQ sobre 1.024 ejemplos barajados del conjunto PerfectBlend. El script de reproducción incluido en la model card aplica NVFP4 a los expertos enrutados y FP8 dinámico con pesos min-max sin memoria en una única llamada `oneshot`, cuantizando también las proyecciones de expertos enrutados MTP en FP8. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto a partir de entradas de texto, imagen y vídeo (pipeline image-text-to-text).
- Razonamiento de múltiples pasos, con modo de razonamiento configurable mediante el parser `qwen4` de vLLM.
- Generación de código y resolución de tareas de ingeniería de software (evaluado en SWE-bench Verified y DeepSWE 1.1).
- Razonamiento científico y matemático (evaluado en GPQA Diamond).
- Seguimiento de instrucciones (evaluado en MMLU 5-shot).
- Soporte de tool calling y function calling, con `--enable-auto-tool-choice` y parser `qwen4`.
- Capacidades agénticas multi-paso, con uso intensivo de tokens en tareas de agente (hasta ~114.000 tokens de salida de media en DeepSWE 1.1).
- Decodificación especulativa mediante MTP con tres tokens especulativos.
- Capacidades multilingües: no disponible.

## Casos de uso

- **Atención al cliente multimodal**: el modelo puede gestionar conversaciones multi-turno con entrada de texto e imágenes (por ejemplo, capturas de pantalla o fotos de productos) y generar respuestas textuales, aprovechando su naturaleza image-text-to-text y el soporte de tool calling para consultar sistemas internos.
- **Generación de código en producción**: con soporte de tool calling y un rendimiento del 74,80 % en SWE-bench Verified, puede integrarse en pipelines de CI/CD para resolver issues, generar parches y ejecutar tareas de agente con múltiples llamadas al modelo.
- **Asistencia en ingeniería de software agéntica**: su capacidad de usar decenas de miles de tokens por caso en tareas DeepSWE lo hace adecuado para agentes que exploran repositorios, ejecutan pruebas y refinan soluciones de forma iterativa.
- **Análisis de documentos con imágenes**: extracción de información de facturas, formularios o informes escaneados, combinando entrada visual y razonamiento textual en una sola pasada.
- **Razonamiento científico y técnico**: respuesta a preguntas de nivel experto (GPQA Diamond) en dominios de física, química y biología, útil en herramientas de apoyo a investigadores.
- **Despliegue de alto rendimiento en Blackwell**: servir el modelo con vLLM en GPUs B200 usando NVFP4 y MTP para maximizar el throughput de tokens de salida manteniendo la precisión del modelo BF16.
- **Procesamiento de vídeo para descripción y resumen**: al aceptar vídeo como entrada, puede generar descripciones textuales de secuencias, útil en moderación de contenido o accesibilidad.

## Benchmarks y rendimiento

| Categoria | Benchmark | Qwen4-35B-A3B BF16 | RadixArk NVFP4 | RedHatAI NVFP4 |
|---|---|---|---|---|
| Razonamiento | GPQA Diamond (198) | 83,84 % (166/198) | 82,83 % (164/198) | 82,32 % (163/198) |
| Seguimiento de instrucciones | MMLU 5-shot (14.015) | 90,47 % (12.680/14.015) | 90,14 % (12.633/14.015) | 90,15 % (12.635/14.015) |
| Código | SWE-bench Verified (500) | 74,80 % (374/500) | 75,20 % (376/500) | 74,80 % (374/500) |
| Código | DeepSWE 1.1 (113) | 53,98 % (61/113) | 56,64 % (64/113) | 63,72 % (72/113) |

La recuperación media no ponderada en las cuatro tareas es del 103,97 % para este checkpoint y del 100,97 % para RadixArk. El uso de tokens de salida (media / P95) es de 6.145,7 / 32.768 en GPQA, 427,9 / 1.335,3 en MMLU, 42.793,5 / 81.905,3 en SWE-bench y 114.644,1 / 167.737,8 en DeepSWE. En la comparativa de latencia-throughput en MBPP sobre una NVIDIA B200 con vLLM MTP y tres tokens especulativos, la model card presenta cuatro curvas (BF16, RadixArk NVFP4, NVFP4 con MTP BF16 y NVFP4 con MTP FP8) sin valores numéricos tabulados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 66,9 GB en el repositorio, y la cuantización NVFP4/FP8 reduce la memoria frente al BF16.
- GPU recomendadas: NVIDIA Blackwell (B200), según la model card, que indica que la cuantización NVFP4 está optimizada para estas GPUs.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM (con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, parser `qwen4` y configuración especulativa MTP con tres tokens). Compatible con transformers y compressed-tensors.
- Latencia y throughput: la model card incluye una gráfica de latencia media por petición frente a throughput de tokens de salida en MBPP sobre B200 con concurrencia variable, pero no se proporcionan cifras numéricas concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos (MoE) | no disponible | GPQA 82,32 %; MMLU 90,15 %; SWE-bench 74,80 %; DeepSWE 63,72 % | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos (MoE) | no disponible | GPQA 82,83 %; MMLU 90,14 %; SWE-bench 75,20 %; DeepSWE 56,64 % | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos (MoE) | no disponible | GPQA 83,84 %; MMLU 90,47 %; SWE-bench 74,80 %; DeepSWE 53,98 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantización NVFP4 está optimizada para GPUs Blackwell; en hardware anterior el rendimiento puede degradarse o no ser compatible.
- El recuento de parámetros (35B totales / 3B activos) procede de la nomenclatura del modelo y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni longitud de contexto.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- El uso intensivo de tokens en tareas agénticas (más de 100.000 tokens de salida de media en DeepSWE) implica costes de inferencia elevados.
- La decodificación especulativa MTP requiere configuración específica en vLLM y puede no estar soportada en todos los backends.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de vLLM: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- LLM Compressor: https://github.com/vllm-project/llm-compressor
