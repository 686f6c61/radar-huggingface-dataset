# Xylolabs/gemma-4-26B-A4B-it-MLX-6bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-MLX-6bit` es una cuantización de 6 bits en formato MLX del modelo `google/gemma-4-26B-A4B-it` de Google DeepMind, publicada por Xylolabs el 11 de diciembre de 2026. El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y de mezcla de expertos (MoE) y está orientada a generación de texto, razonamiento, código y comprensión multimodal (texto e imagen). Esta variante concreta conserva el pipeline de `text-generation` y se distribuye como safetensors en biblioteca MLX, con un tamaño de repositorio de 21,7 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 26B parámetros totales y 4B parámetros activos en hardware Apple Silicon mediante `mlx-lm`, reduciendo el peso de los pesos a 6 bits con una pérdida de precisión medida y documentada. El autor reporta métricas de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2, conversación y texto reservado, lo que facilita evaluar el compromiso entre tamaño y fidelidad antes de desplegarlo.

La cuantización emplea una estrategia mixta: los routers de las 30 capas y algunos parámetros de norma se mantienen en 8 bits o BF16/FP32, mientras que embeddings, atención, MLP densos y los 30x128 expertos se cuantizan a 6 bits con `group_size=64`. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante intercalada con atención global completa; variante MoE (26B A4B) |
| Parametros totales | 26B (según nomenclatura del modelo base `gemma-4-26B-A4B-it`; no verificado en la información disponible) |
| Parametros activos | 4B (según nomenclatura A4B; no verificado en la información disponible) |
| Longitud de contexto | Hasta 256K tokens en los modelos medianos de Gemma 4 (dato de familia; no confirmado específicamente para esta variante) |
| Tipos de cuantizacion | 6-bit affine con `group_size=64` en embeddings, atención, MLP densos y expertos; 8-bit affine en routers; BF16/FP32 en visión y parámetros de norma/escala |
| Idiomas soportados | Más de 140 idiomas según la familia Gemma 4; no disponible desglose específico para esta variante |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), tamaño de repositorio 21,7 GB |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un transformer de mezcla de expertos (MoE) con 26B parámetros totales y aproximadamente 4B activos por token. Emplea un mecanismo de atención híbrido que intercala atención local de ventana deslizante con atención global completa, lo que permite manejar contextos largos (hasta 256K tokens en los modelos medianos de la familia) con un coste computacional reducido en las capas locales. La familia Gemma 4 incluye variantes densas y MoE, y esta variante concreta corresponde a la MoE de tamaño medio.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de la familia menciona que los modelos están disponibles en variantes pre-entrenadas e instruidas, y que la versión `-it` está ajustada para instrucciones. La cuantización de esta ficha se realizó con OBS (Optimization-Based Quantization) sobre el checkpoint `4d7ae4984b7d` del modelo base, con un mapa de precisión por grupos de capas que preserva en mayor precisión los routers y los parámetros de norma.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Capacidades de programación y resolución de problemas matemáticos.
- Comprensión multimodal de texto e imagen con soporte de relación de aspecto y resolución variables; soporte de vídeo y audio en los modelos E2B, E4B y 12B de la familia (no confirmado para esta variante de 26B).
- Soporte nativo de function calling y tool calling.
- Capacidades agénticas y de razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingüe en más de 140 idiomas según la familia.
- Ejecución local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo puede generar y revisar código con tool calling integrado en flujos de trabajo de edición, aprovechando la cuantización de 6 bits para caber en memoria unificada de equipos Apple Silicon de gama alta.
- Atención al cliente multi-turno: la ventana de contexto de hasta 256K tokens (según la familia) permite mantener historiales largos de conversación y documentos de referencia sin truncar.
- Agentes autónomos con razonamiento multi-paso: el soporte nativo de function calling y el modo de pensamiento configurable lo hacen adecuado para pipelines de agentes que planifican y ejecutan herramientas.
- Análisis de documentos e imágenes: la torre de visión en BF16/FP32 permite procesar capturas, diagramas o documentos escaneados junto con texto en un mismo flujo.
- Generación aumentada por recuperación (RAG) en local: el contexto largo y el soporte multilingüe permiten indexar y consultar corpus extensos sin depender de la nube.
- Evaluación de cuantizaciones en investigación: las métricas KL y top-1 publicadas frente a BF16 permiten comparar el impacto de 4, 6 y 8 bits en tareas de chat y texto reservado antes de elegir un despliegue.
- Prototipado de asistentes multilingües: con más de 140 idiomas declarados en la familia, sirve para pruebas de conversación en idiomas distintos del inglés en entornos locales.

## Benchmarks y rendimiento

La model card del autor publica métricas de fidelidad de la cuantización frente a BF16, medidas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, conversación y texto reservado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 21,647 | 0,997255 | 71,93% | 0,692054 | 78,81% | 0,879581 | 75,31% | 7/7 |
| Xylolabs MLX 8-bit | 26,811 | 0,743817 | 76,27% | 0,501671 | 82,75% | 0,634294 | 79,60% | 7/7 |
| Xylolabs MLX 4-bit | 14,468 | 1,860242 | 59,86% | 1,487521 | 66,80% | 1,699165 | 63,73% | 7/7 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 21,7 GB en pesos de 6 bits; se necesita memoria adicional para el contexto KV y el runtime de MLX. Con 4B parámetros activos, el coste por token es menor que en un modelo denso de 26B.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para alojar los 21,7 GB de pesos más el contexto (equipos con 32 GB o más de memoria unificada son el objetivo natural de MLX). El autor midió las métricas de precisión en NVIDIA H200 con `mlx-lm`, aunque MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta con memoria unificada amplia; no se dispone de datos para GPUs NVIDIA de consumo con esta variante MLX.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/gemma-4-26B-A4B-it-MLX-6bit --prompt "Hello"`). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-MLX-6bit | 26B totales / 4B activos | Hasta 256K (familia) | Apache 2.0 | Safetensors MLX, 6-bit | 21,647 GB; KL WikiText-2 0,997; top-1 71,93% |
| Xylolabs/gemma-4-26B-A4B-it-MLX-8bit | 26B totales / 4B activos | Hasta 256K (familia) | Apache 2.0 | Safetensors MLX, 8-bit | 26,811 GB; KL WikiText-2 0,744; top-1 76,27% |
| Xylolabs/gemma-4-26B-A4B-it-MLX-4bit | 26B totales / 4B activos | Hasta 256K (familia) | Apache 2.0 | Safetensors MLX, 4-bit | 14,468 GB; KL WikiText-2 1,860; top-1 59,86% |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | Hasta 256K (familia) | Apache 2.0 | Safetensors BF16 | Modelo base sin cuantizar; referencia de precisión |

## Limitaciones y advertencias

- La cuantización a 6 bits introduce degradación medible frente a BF16: KL de 0,997 en WikiText-2 y 0,692 en chat, con acuerdo top-1 del 71,93% y 78,81% respectivamente.
- El modelo base es un modelo de lenguaje y puede alucinar; no se han publicado evaluaciones de sesgo en la información disponible.
- La variante MLX está orientada a Apple Silicon; no se garantiza su funcionamiento en otros backends sin conversión.
- El contexto de 256K corresponde a la familia Gemma 4 y no está confirmado específicamente para esta variante cuantizada.
- Aunque la licencia declarada es Apache 2.0, conviene verificar los términos de la licencia de Gemma 4 enlazada por Google antes de uso comercial, ya que la model card del modelo base enlaza a `ai.google.dev/gemma/docs/gemma_4_license`.
- El recuento de parámetros no está verificado en la información disponible; el tamaño de 26B/4B procede de la nomenclatura del modelo base.
- No se dispone de datos de latencia, throughput ni requisitos de memoria KV para contextos largos en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
