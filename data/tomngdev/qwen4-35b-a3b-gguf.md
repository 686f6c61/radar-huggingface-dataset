# tomngdev/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 35.896.231.808 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B). El modelo es multimodal, con pipeline image-text-to-text, lo que indica capacidad de procesar imágenes además de texto. Esta ficha describe la versión cuantizada en formato GGUF publicada por el usuario tomngdev, que facilita su despliegue en llama.cpp y entornos de inferencia local.

La relevancia de esta publicación radica en que ofrece cuantizaciones optimizadas con imatrix (matriz de importancia) para reducir la pérdida de calidad respecto al modelo original en BF16. Incluye variantes desde Q4_K_L hasta Q8_K_L, con métricas de divergencia KL y perplejidad publicadas, lo que permite a los desarrolladores elegir el equilibrio entre tamaño y fidelidad. Además, incorpora un chat template personalizado con soporte para modos de razonamiento (thinking) y parámetros de esfuerzo de razonamiento.

El modelo base se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas. La versión GGUF mantiene esa licencia y añade pesos MTP (multi-token prediction) cuantizados a Q8_0, junto con pesos PLE/Engram que deben cargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_K_L, Q6_K_XL, Q6_K_L, UD-Q6_K_XL, Q4_K_XL, Q4_K_L |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 35.900 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. La pipeline image-text-to-text indica que el modelo base incorpora un codificador visual y está diseñado para tareas multimodales. La model card de la versión cuantizada menciona la inclusión de pesos MTP (multi-token prediction) cuantizados a Q8_0, una técnica de decodificación especulativa que acelera la generación al predecir varios tokens por paso.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La cuantización se realizó con llama-quantize usando el flag `--target-bpw` y una imatrix generada por unsloth, con algunos tensores mantenidos en BF16 según el archivo recipe.txt. Los pesos PLE/Engram deben descargarse y cargarse por separado mediante los flags `--shard` o `--ple`.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag "conversational".
- Procesamiento de imágenes y texto (pipeline image-text-to-text), lo que habilita tareas de visión-lenguaje.
- Razonamiento con modo thinking configurable mediante el parámetro `enable_thinking` y mapeo de `reasoning_effort` (off, low, high, xhigh).
- Decodificación especulativa mediante pesos MTP, que acelera la inferencia.
- Soporte de chat template personalizado compatible con roles de Anthropic (`message.thinking`).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede gestionar diálogos multi-turno que incluyan imágenes, adecuado para aplicaciones de soporte técnico donde el usuario comparte capturas de pantalla.
- Análisis de documentos con imágenes: al procesar image-text-to-text, puede extraer información de gráficos, diagramas o formularios escaneados combinados con texto.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_L (24,54 GB) y Q4_K_XL (25,38 GB) permiten ejecutar el modelo en GPUs de consumo alto o en configuraciones multi-GPU, con pérdida de calidad medida (KLD de 0,0323 y 0,0302 respectivamente).
- Generación de código asistida: aunque no se detalla explícitamente, un modelo MoE de este tamaño con modo thinking es adecuado para tareas de programación en entornos de desarrollo integrado mediante llama.cpp.
- Razonamiento con esfuerzo configurable: el mapeo de `reasoning_effort` permite ajustar la profundidad de razonamiento según la tarea, útil en pipelines donde se requiere latencia baja (off/low) o máxima precisión (xhigh).
- Servicio de inferencia con llama-server: el comando documentado con `--spec-type draft-mtp` y parámetros de decodificación especulativa permite desplegar el modelo como servidor compatible con la API de OpenAI.
- Investigación en cuantización: las métricas publicadas (KLD, PPL, same top-p) permiten evaluar el impacto de distintas recetas de cuantización en la calidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye métricas de calidad de cuantización calculadas sobre wikitext-2 (100 chunks, temperatura 1.0, top-p 0.95, top-k 20, contexto 2048, seed 42):

| Cuantizacion | Tamano (GB) | BPW | KLD media | PPL | Same top-p |
|---|---|---|---|---|---|
| BF16 | 71,85 | 16,0104 | - | - | - |
| Q8_K_L | 40,51 | 9,0262 | 0,0142 | 6,5825 | 95,18% |
| Q6_K_XL | 34,52 | 7,6623 | 0,0177 | 6,5910 | 94,68% |
| Q6_K_L | 32,57 | 7,2566 | 0,0185 | 6,5942 | 94,55% |
| UD-Q6_K_XL | 30,45 | 6,7840 | 0,0209 | 6,5885 | 94,07% |
| Q4_K_XL | 25,38 | 5,6435 | 0,0302 | 6,6055 | 92,86% |
| Q4_K_L | 24,54 | 5,4656 | 0,0323 | 6,5958 | 92,70% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~25 GB (Q4_K_L) hasta ~72 GB (BF16). La variante Q8_K_L requiere ~41 GB.
- GPU recomendadas: para BF16, A100 80 GB o H100; para Q6_K_XL (~35 GB), A100 40 GB o dos RTX 4090; para Q4_K_XL (~25 GB), una RTX 4090 (24 GB) puede quedarse justa, por lo que se recomienda RTX 4090 con offloading parcial o dos GPUs.
- Cabe en GPU de consumo: Q4_K_L y Q4_K_XL son las opciones más viables en GPUs de 24 GB con offloading parcial; el resto requiere múltiples GPUs o VRAM profesional.
- Opciones de despliegue: llama.cpp (llama-server documentado), y por compatibilidad GGUF también Ollama, LM Studio y otras herramientas basadas en llama.cpp. No se menciona soporte para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponible. La decodificación especulativa con MTP (`--spec-draft-n-max 3`, `--spec-draft-p-min 0.75`) está documentada para mejorar el throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede mencionar que el propio ecosistema Qwen ofrece variantes cuantizadas por unsloth (unsloth/Qwen4-35B-A3B-GGUF), que sirve como referencia de imatrix para esta publicación, pero no se dispone de datos de rendimiento comparativo entre ambas versiones más allá de las métricas de cuantización.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | safetensors |
| tomngdev/Qwen4-35B-A3B-GGUF | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | GGUF |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- Los pesos PLE/Engram deben descargarse y cargarse por separado; sin ellos el modelo no funciona correctamente.
- Las cuantizaciones Q4 introducen una divergencia medible (KLD de 0,030-0,032 y same top-p de ~92,7-92,9%), lo que puede degradar tareas sensibles a la precisión.
- El chat template es personalizado y difiere del original; los usuarios deben verificar la compatibilidad con sus pipelines existentes.
- No se dispone de información sobre sesgos, tasas de alucinación ni limitaciones idiomáticas específicas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen4-35B-A3B por si hubiera condiciones adicionales no reflejadas en la información disponible.
- El tamaño del repositorio (569 GB) implica una descarga considerable; se recomienda seleccionar únicamente la cuantización necesaria.
- La fecha de creación (2026-12-04) y actualización (2026-12-08) indican que el modelo es reciente; puede haber cambios en los pesos o templates posteriores a esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tomngdev/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imatrix de referencia (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/imatrix_unsloth.gguf_file
- Chat template: https://huggingface.co/tomngdev/Qwen4-35B-A3B-GGUF/blob/main/chat_template.jinja
- Receta de cuantización: https://huggingface.co/tomngdev/Qwen4-35B-A3B-GGUF/blob/main/recipe.txt
- Plantillas de chat de referencia: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
