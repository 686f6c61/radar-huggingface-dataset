# Pentar0o/NemoChonk-Nano-95B-A7B-MLX-MXFP4-BF16

## Resumen

NemoChonk-Nano-95B-A7B-MLX-MXFP4-BF16 es una conversión al formato MLX del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI, realizada por el usuario Pentar0o para su ejecución en Apple Silicon. El modelo original es un Mixture-of-Experts (MoE) de 95,2 mil millones de parámetros totales con 6,7 mil millones activos por token, pensado para generación de texto y razonamiento con un modo de esfuerzo de reflexión configurable (`reasoning_effort`: low, high, max).

La conversión mantiene intactos los expertos enrutados en formato MXFP4 nativo de Mistral (valores E2M1 de 4 bits con una escala E8M0 por grupo de 32), sin recuantización, mientras que el tronco denso (atención lineal GDP, atención dispersa DSA, proyecciones, embeddings y cabeza de salida) permanece en BF16. El resultado ocupa 58,0 GB en disco y unos 55 GB en memoria una vez cargado (pico de 68 GB), por lo que requiere una máquina de al menos 96 GB de memoria unificada.

Es relevante porque permite ejecutar un MoE de ~95B en hardware Apple con un formato de pesos optimizado para MLX, manteniendo los bytes originales de Mistral en los expertos y ofreciendo variantes alternativas en 8 y 6 bits para ajustar el consumo de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con atención lineal GDP y atención dispersa DSA; 28 bloques × 512 expertos enrutados |
| Parámetros totales | 95,2 mil millones |
| Parámetros activos | 6,7 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Expertos enrutados en MXFP4 (E2M1 4 bits + escala E8M0 por grupo de 32); tronco denso en BF16; variantes alternativas en 8 bits y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | MLX safetensors (mxfp4 + bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 28 bloques y 512 expertos enrutados por bloque, con 6,7B parámetros activos por token sobre un total de 95,2B. La arquitectura incorpora atención lineal GDP y atención dispersa DSA en el tronco denso. En esta conversión, los expertos conservan los bytes MXFP4 originales de Mistral sin recuantización, y el tronco denso mantiene el BF16 original. Los pesos de lectura, escritura y retención del residuo largo se precalculan en F32.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un modo de esfuerzo de reflexión (`reasoning_effort`: low, high, max) integrado en la plantilla de chat conforme al formato de instrucción v15 de `mistral-common`. El tokenizador Tekken v15 tiene 1.000 tokens especiales y 261.144 tokens ordinarios. Esta conversión es solo de texto: se descartan el codificador de imágenes y la cabeza de predicción multi-token del repositorio original.

## Capacidades

- Generación de texto y razonamiento con modo de reflexión configurable (`reasoning_effort`: low, high, max).
- Generación de código: 158/164 problemas resueltos en HumanEval (96,3 %) con temperatura 0 y esfuerzo "low".
- Soporte de llamadas a herramientas (tool calling): 91/96 en un conjunto de 32 casos jugados 3 veces.
- Capacidades conversacionales según la pipeline `text-generation` y `conversational`.
- Capacidades multilingües: no disponible.
- Capacidades de visión: no disponibles en esta conversión (el codificador de imágenes del original se descarta).
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de código en local para Apple Silicon: el modelo resuelve el 96,3 % de HumanEval y puede ejecutarse en un Mac Studio de 96 GB con MLX, integrándose en flujos de autocompletado o revisión de código sin depender de la nube.
- Agentes con tool calling: los 91/96 aciertos en llamadas a herramientas lo hacen adecuado para pipelines de agentes que invocan APIs o funciones externas en entornos de desarrollo local.
- Razonamiento con esfuerzo ajustable: el parámetro `reasoning_effort` permite elegir entre respuestas rápidas (low) y deliberación extensa (high/max) según la tarea, útil para depuración de problemas complejos o planificación multi-paso.
- Procesamiento de prompts largos: con una velocidad de lectura de 2.100–2.200 tokens/s para prompts de 16.000 tokens, es viable para análisis de documentos extensos o resúmenes de código en local.
- Chat conversacional multi-turno: la plantilla de chat conforme al formato v15 de `mistral-common` y la pipeline conversacional permiten construir asistentes de chat con historial de conversación.
- Evaluación e investigación de arquitecturas MoE: al conservar los expertos MXFP4 nativos sin recuantización, sirve como referencia para estudiar el comportamiento de MoE de ~95B en hardware consumer de Apple.
- Despliegue con API compatible OpenAI/Anthropic: mediante el portaje Swift para mlx-swift-lm usado por Tohru AI Engine, se puede exponer el modelo como servidor local compatible con APIs estándar.

## Benchmarks y rendimiento

Medidas publicadas en la model card (Mac Studio M5 Ultra 96 GB, Tohru AI Engine, 18/12/2026):

| Benchmark | Resultado |
|---|---|
| HumanEval (164 problemas, temperatura 0, esfuerzo "low") | 158/164 (96,3 %) |
| Llamadas a herramientas (32 casos × 3 ejecuciones) | 91/96 |
| Generación | 48,5 tokens/s |
| Lectura de prompt de 16.000 tokens | ~2.100–2.200 tokens/s |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria: 55 GB ocupados una vez cargado, pico de 68 GB; se recomienda un mínimo de 96 GB de memoria unificada (Mac Studio M5 Ultra 96 GB como referencia).
- Tamaño en disco: 58,0 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 96 GB (Mac Studio M5 Ultra). No cabe en GPUs consumer NVIDIA de 24 GB ni en Macs de 64 GB o menos.
- Opciones de despliegue: MLX (`mlx_lm.load`) mediante la propuesta de integración ml-explore/mlx-lm#2203 (revisión `2c56535`), y portaje Swift para mlx-swift-lm usado por Tohru AI Engine (API compatible OpenAI y Anthropic, no publicado aún).
- Latencia y throughput: 48,5 tokens/s de generación y ~2.100–2.200 tokens/s de lectura de prompt en Mac Studio M5 Ultra 96 GB. El débito es idéntico en las tres variantes (BF16, 8 bits, 6 bits) porque depende de los pesos activos por token, no de la precisión del tronco.
- Ajustes recomendados por Mistral: `temperature` 1.0, `top_p` 1.0, `min_p` 0.005. A temperatura 0 y esfuerzo "high", el modelo puede deliberar muy largo en tareas de programación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-MLX-MXFP4-BF16 (esta variante) | 95,2B totales / 6,7B activos | no disponible | HumanEval 96,3 %; tool calling 91/96 | Mistral 5 Ecosystem Open-Weight License | Hugging Face (MLX) |
| NemoChonk-Nano-95B-A7B-MLX-MXFP4-8bit | 95,2B totales / 6,7B activos | no disponible | Mismo débito (depende de pesos activos) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (MLX) |
| NemoChonk-Nano-95B-A7B-MLX-MXFP4-6bit | 95,2B totales / 6,7B activos | no disponible | Mismo débito (depende de pesos activos) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (MLX) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95,2B totales / 6,7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

Las tres variantes MLX se diferencian únicamente en la precisión del tronco denso (BF16, 8 bits, 6 bits), con ~6 GB de diferencia entre BF16 y 6 bits; el débito es el mismo. El original incluye además codificador de imágenes y cabeza de predicción multi-token, descartados en esta conversión.

## Limitaciones y advertencias

- La arquitectura `nemochonk` no está en una versión publicada de mlx-lm; la compatibilidad depende de la propuesta ml-explore/mlx-lm#2203, aún abierta, y los nombres de tensores pueden cambiar en su versión final.
- El portaje Swift para mlx-swift-lm no está publicado.
- Esta conversión es solo de texto: no incluye visión ni predicción multi-token del original.
- A temperatura 0 y esfuerzo "high", el modelo puede deliberar excesivamente en tareas de programación; se recomienda el muestreo sugerido por Mistral.
- Licencia "Mistral 5 Ecosystem Open-Weight License": es necesario conservar `LICENSE.md` en cualquier copia y revisar las restricciones de uso comercial de dicha licencia.
- Riesgo de alucinación y sesgos: no disponible información específica en la model card.
- Idiomas soportados: no disponible.
- Longitud de contexto: no disponible.
- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Requiere hardware Apple Silicon con al menos 96 GB de memoria unificada; no es desplegable en GPUs consumer estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Pentar0o/NemoChonk-Nano-95B-A7B-MLX-MXFP4-BF16
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante 8 bits: https://huggingface.co/Pentar0o/NemoChonk-Nano-95B-A7B-MLX-MXFP4-8bit
- Variante 6 bits: https://huggingface.co/Pentar0o/NemoChonk-Nano-95B-A7B-MLX-MXFP4-6bit
- Propuesta de integración en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2203
