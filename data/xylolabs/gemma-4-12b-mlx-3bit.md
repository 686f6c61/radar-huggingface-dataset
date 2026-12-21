# Xylolabs/gemma-4-12B-MLX-3bit

## Resumen

`Xylolabs/gemma-4-12B-MLX-3bit` es una versión cuantizada a 3 bits en formato MLX del modelo multimodal `google/gemma-4-12B`, publicada por Xylolabs. El modelo base forma parte de la familia Gemma 4 de Google DeepMind, diseñada para ejecución local con soporte nativo de texto, imagen, audio y vídeo sin encoders externos (arquitectura "unified" o encoder-free). Esta variante concreta reduce el peso de los pesos a 5,98 GB para facilitar la inferencia en equipos con memoria limitada (portátiles Apple Silicon, GPUs de consumo).

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 12B parámetros en hardware de consumo, a costa de una degradación medible de precisión (KL de 0,179 en WikiText-2 y 85,35 % de top-1 frente a BF16). Es una opción práctica cuando la restricción de memoria es prioritaria sobre la fidelidad de la salida.

El modelo se distribuye bajo licencia Apache 2.0, con librería `mlx` y pipeline `image-text-to-text`. El repositorio ocupa 6,0 GB y el autor indica que está pensado para uso con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 Unified (multimodal encoder-free, transformer; densa o MoE según variante del modelo base, no confirmado para 12B) |
| Parametros totales | 12B (según nombre del modelo base; no verificado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K tokens (modelos medianos de Gemma 4; no confirmado específicamente para 12B) |
| Tipos de cuantizacion | 3-bit MLX (esta variante); el autor publica también 4-bit, 6-bit y 8-bit |
| Idiomas soportados | más de 140 idiomas (según la familia Gemma 4; no verificado para esta cuantización) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5,98 GB en disco para la variante 3-bit |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B` pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y Mixture-of-Experts en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B). La variante 12B es multimodal "unified": procesa texto, imagen, audio y vídeo de forma nativa sin encoders separados, lo que reduce el tamaño de despliegue. La familia incorpora modos de razonamiento configurables (etiquetas think), soporte nativo del rol `system` y ventanas de contexto de 128K (modelos pequeños) o 256K (modelos medianos).

Esta versión de Xylolabs es una conversión y cuantización a 3 bits del checkpoint `google/gemma-4-12B` (revisión `1a2c77293925`) usando la librería MLX. No se ha realizado ningún entrenamiento adicional: es una transformación de pesos. El autor reporta métricas de fidelidad frente a BF16 medidas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto reservado.

## Capacidades

- Generación de texto multimodal: entrada de texto e imagen (pipeline `image-text-to-text`).
- Comprensión de audio y vídeo de forma nativa según la familia Gemma 4 (no confirmado explícitamente para esta cuantización 3-bit).
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Soporte de function calling / tool calling nativo en la familia Gemma 4.
- Capacidades agénticas y razonamiento multi-paso (según la model card de la familia).
- Multilingüe: más de 140 idiomas según la familia Gemma 4.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Generación de código y matemáticas (capacidades declaradas para la familia, sin benchmarks específicos en la información disponible).

## Casos de uso

- Inferencia local en portátiles Apple Silicon: la cuantización 3-bit (5,98 GB) permite ejecutar el modelo con `mlx_lm` en equipos con 16-24 GB de memoria unificada, útil para prototipos y demos sin GPU dedicada.
- Asistentes multimodales en dispositivo: el pipeline `image-text-to-text` permite describir imágenes o responder preguntas sobre capturas en aplicaciones locales con requisitos de memoria reducidos.
- Procesamiento de documentos con imagen y texto: análisis de capturas, diagramas o formularios combinando entrada visual y textual en una sola pasada.
- Experimentación con agentes y tool calling: el soporte nativo de function calling de la familia permite construir agentes de múltiples pasos en entornos de desarrollo con recursos limitados.
- Evaluación de cuantizaciones: útil como referencia para comparar la degradación de precisión (KL, top-1) frente a las variantes 4-bit, 6-bit y 8-bit del mismo autor.
- Chat multilingüe de bajo coste: conversaciones en más de 140 idiomas en entornos sin acceso a la nube, aceptando la pérdida de fidelidad propia de 3 bits.
- Clasificación y extracción de información sobre texto e imagen en pipelines de investigación con presupuesto de memoria ajustado.

## Benchmarks y rendimiento

Métricas de fidelidad frente a BF16 reportadas por el autor (medidas en NVIDIA H200 con `mlx-lm`):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,98 GB | 0,179380 | 85,35 % | 0,119189 | 87,04 % | 0,208921 | 83,25 % | 7/7 |
| Xylolabs MLX 4-bit | 6,90 GB | 0,054240 | 91,54 % | 0,036347 | 92,49 % | 0,075444 | 88,82 % | no disponible |
| Xylolabs MLX 6-bit | 10,11 GB | 0,005160 | 96,69 % | 0,003740 | 97,55 % | 0,008998 | 96,33 % | 7/7 |
| Xylolabs MLX 8-bit | 12,65 GB | 0,004251 | 97,52 % | 0,002580 | 98,00 % | 0,006829 | 97,16 % | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card del autor indica que la variante 3-bit está "por debajo de 4,5 bits por peso: para uso con memoria limitada".

## Requisitos de hardware

- VRAM/memoria estimada: 5,98 GB de pesos en disco; en inferencia se requiere memoria adicional para el contexto y las cachés KV. Con contexto largo (hasta 256K tokens) el consumo crece significativamente.
- GPU recomendadas: el formato MLX está optimizado para Apple Silicon (M1/M2/M3/M4 con memoria unificada). El autor reporta mediciones en NVIDIA H200 con `mlx-lm`, aunque MLX no es el runtime nativo de NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 16 GB o más de memoria unificada; en GPUs NVIDIA de consumo requeriría conversión a otro formato (GGUF, etc.), no disponible en este repo.
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/gemma-4-12B-MLX-3bit --prompt "Hello"`; librería `mlx` y `ml-explore/mlx-lm`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-MLX-3bit | 12B (base) | hasta 256K (familia) | 3-bit MLX, 5,98 GB | Apache 2.0 | Hugging Face (164 descargas) |
| Xylolabs/gemma-4-12B-MLX-4bit | 12B (base) | hasta 256K (familia) | 4-bit MLX, 6,90 GB | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-12B-MLX-8bit | 12B (base) | hasta 256K (familia) | 8-bit MLX, 12,65 GB | Apache 2.0 | Hugging Face |
| google/gemma-4-12B | 12B | hasta 256K (familia) | BF16 (original) | Apache 2.0 | Hugging Face |

La comparativa natural es con las otras cuantizaciones del mismo autor: la 3-bit ofrece el menor tamaño (5,98 GB) pero la mayor degradación (top-1 de 85,35 % frente a 97,52 % en 8-bit). No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Degradación de precisión notable: KL de 0,179 en WikiText-2 y top-1 de 85,35 %; el propio autor la describe como opción para memoria limitada, no para máxima fidelidad.
- Riesgo de alucinación incrementado por la cuantización agresiva a 3 bits.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- Soporte de audio y vídeo declarado para la familia Gemma 4, pero no confirmado específicamente para esta cuantización 3-bit.
- Formato MLX: requiere Apple Silicon o conversión adicional para GPUs NVIDIA; no hay GGUF ni otros formatos en este repo.
- Idiomas: más de 140 según la familia, pero no verificado para esta variante cuantizada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `google/gemma-4-12B` y sus términos asociados.
- Contexto de hasta 256K tokens declarado para modelos medianos de la familia; no confirmado para 12B en esta ficha.
- Repositorio con pocas descargas (164) y 0 likes: menor validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/gemma-4-12b-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
