# Xylolabs/Qwen3.5-9B-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-9B-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs con licencia Apache 2.0. El objetivo es ofrecer los pesos de Qwen3.5-9B en un formato nativo para Apple Silicon (mlx-lm y oMLX), reduciendo el tamaño del repositorio a 6,0 GB (5,99 GB según la tabla de precisión del autor) frente a los 9,80 GB de la variante 8-bit del mismo autor.

La ficha técnica del modelo base es escasa en la información proporcionada: corresponde a la familia Qwen3.5 de 9.000 millones de parámetros, con pipeline declarado `image-text-to-text` en los metadatos de Hugging Face, aunque la model card del autor describe explícitamente "text-only MLX weights". Incluye un drafter MTP (multi-token prediction) de 8 bits de 290 MB para decodificación especulativa en oMLX >= 0.8.6rc1.

Su relevancia actual radica en que permite ejecutar un modelo de 9B en portátiles y equipos de sobremesa con Apple Silicon dentro de una envolvente de memoria muy contenida, con métricas de fidelidad frente a BF16 publicadas (KL y top-1 sobre WikiText-2, conjunto de chat y conjunto held-out), lo que facilita decidir el equilibrio entre tamaño y degradación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); el autor no detalla la arquitectura interna en la información disponible |
| Parametros totales | 9B (según el nombre del modelo base Qwen/Qwen3.5-9B; recuento no verificado por el autor de la ficha) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (variante publicada); el autor publica además 3, 6 y 8 bits como repositorios separados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); incluye `model-mtp.safetensors` (290 MB) como drafter MTP de 8 bits |
| Tamano del repositorio | 6,0 GB (5,99 GB en la tabla de precisión del autor) |
| Biblioteca | mlx (mlx-lm 0.32.2; oMLX >= 0.8.6rc1 para MTP) |
| Pipeline declarado | image-text-to-text (metadatos de Hugging Face) |
| Fecha de creacion / actualizacion | 2026-11-26 / 2026-12-24 |
| Descargas | 939 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento nuevo: Xylolabs convierte los pesos de Qwen/Qwen3.5-9B a MLX y los cuantiza a 4 bits, según indica la propia model card ("We converted the weights to MLX and quantized them"). No se especifica en la información disponible el esquema de cuantización (grupo por canal, escalas de punto flotante, calibración) ni el número de tokens o la composición del conjunto de entrenamiento del modelo base.

La innovación destacable de esta publicación es la inclusión de un drafter MTP de 8 bits (`model-mtp.safetensors`, 290 MB, 29 tensores `language_model.mtp.*` extraídos del commit `c202236235`), pensado para decodificación especulativa en oMLX >= 0.8.6rc1. Según el autor, el modelo "piensa por defecto" y la ficha menciona etiquetas think que pueden desactivarse con `--chat-template-config '{"enable_thinking": false}'`. La página de `oMLX` permite habilitar el MTP con `mtp_enabled = true` en la configuración del modelo.

El autor publica, además, datos de fidelidad de la cuantización frente a una referencia BF16, medidos como divergencia KL y acuerdo top-1 en tres conjuntos (WikiText-2, chat y held-out).

## Capacidades

- Generación de texto conversacional, con pipeline declarado `image-text-to-text` en los metadatos de Hugging Face; el autor describe, sin embargo, los pesos como "text-only MLX weights", por lo que el soporte de imagen no está confirmado.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable mediante la configuración de plantilla de chat `enable_thinking: false` para respuestas directas.
- Decodificación especulativa con drafter MTP de 8 bits integrado para oMLX >= 0.8.6rc1.
- Ejecución nativa en Apple Silicon mediante `mlx-lm` 0.32.2 y `oMLX`.
- Captura, no verificada en los metadatos: la información disponible no detalla tool calling, function calling, uso de agentes, capacidades matemáticas o multilingüismo del modelo base. El autor no publica esas capacidades en la ficha.

## Casos de uso

- Asistente local en portátiles Apple Silicon: el tamaño de 5,99 GB permite cargar el modelo en equipos con 16-18 GB de memoria unificada y mantener conversaciones con `mlx_lm.chat`, sin GPU dedicada ni conexión a red.
- Agentes de código en el propio equipo: la model card incluye un prompt directo para que un agente de programación instale `mlx-lm` y ejecute el modelo con `mlx_lm.generate`; el modelo se invoca como backend de tareas de programación/indexación en local.
- Chat con razonamiento controlable: el modo think por defecto es útil para problemas analíticos en local; desactivándolo con `enable_thinking: false` se obtienen respuestas directas para tareas de baja complejidad.
- Servidor local con oMLX: `omlx serve --model-dir ./models` expone el modelo como servicio; activando MTP con `mtp_enabled = true` (oMLX >= 0.8.6rc1) se acelera la generación mediante decodificación especulativa.
- Pruebas de sensibilidad a cuantización: el autor publica repositorios de 3/6/8 bits y tablas de KL/top-1, de modo que el equipo puede medir el impacto del 4 bits en su propia carga antes de fijar un tamaño de despliegue.
- Prototipado offline en investigación: documentación, resumen y generación sobre textos largos sin enviar datos a APIs externas, usando `mlx_lm.generate` como punto de partida; la longitud de contexto no está publicada y debe verificarse en el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada. El autor sí publica métricas de fidelidad de la cuantización frente a BF16 (divergencia KL y acuerdo top-1, menores KL y mayor top-1 son mejores):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (esta ficha) | 5,99 GB | 0,024386 | 92,22 % | 0,017237 | 92,84 % | 0,027930 | 92,30 % |
| Xylolabs MLX 8-bit | 9,804510 GB | 0,000573 | 99,049 % | 0,000806 | 99,157 % | 0,000343 | 98,647 % |
| Xylolabs MLX 6-bit | 7,566 GB | 0,003068 | 97,27 % | - | - | 0,002201 | 97,57 % |
| Xylolabs MLX 3-bit | 4,980 GB | 0,062546 | 88,67 % | 0,047200 | 90,749 % | 0,082314 | 87,72 % |

Referencia de comparación publicada en el repositorio del autor: `accuracy-by-size.csv` y `BENCHMARKS.md`.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: ~6 GB de pesos en 4 bits (5,99 GB), más overhead de KV cache, buffers y el drafter MTP de 290 MB. Con contexto largo, la memoria necesaria crece proporcionalmente al KV cache; la longitud de contexto no está publicada.
- Plataforma: Apple Silicon obligatorio; el formato MLX no se ejecuta en CUDA. GPU recomendadas no disponibles porque la cuantización es específica de Metal/MLX; en la práctica el modelo se ejecuta sobre los SoC Apple M-series.
- Cabe en GPU de consumidor: no en GPUs NVIDIA/AMD de la matriz habitual (A100, H100, RTX 4090) por la dependencia de MLX; sí en Apple Silicon con 16-18 GB de memoria unificada o superior (Mac mini M4, MacBook Pro M-series, etc.), según el tamaño de los pesos y la KV cache.
- Opciones de despliegue: `mlx-lm` 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX` >= 0.8.6rc1 (`omlx serve --model-dir ./models`). Para CUDA habría que buscar una versión equivalente en otro formato; no hay datos en la ficha.
- Latencia y throughput: no disponibles en la información proporcionada. El impacto de MTP especulativo en aceleración de decodificación no está cuantificado por el autor.

## Comparativa con modelos similares

Comparativa dentro de la misma familia de cuantizaciones del autor (medidos en los mismos conjuntos):

| Modelo | Tamaño | WikiText-2 top-1 | Chat top-1 | Held-out top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Xylolabs MLX 4-bit | 5,99 GB | 92,22 % | 92,84 % | 92,30 % | Apache 2.0 | Hugging Face, 939 descargas |
| Xylolabs MLX 6-bit | 7,566 GB | 97,27 % | - | 97,57 % | Apache 2.0 | Hugging Face |
| Xylolabs MLX 8-bit | 9,804510 GB | 99,049 % | 99,157 % | 98,647 % | Apache 2.0 | Hugging Face |
| Xylolabs MLX 3-bit | 4,980 GB | 88,67 % | 90,749 % | 87,72 % | Apache 2.0 | Hugging Face |

Modelo base y alternativas fuera de esta familia: el autor referencia Qwen/Qwen3.5-9B como base, pero en la información disponible no hay datos comparativos frente a otros modelos de 9B (Llama, Mistral, Gemma, etc.) ni frente a cuantizaciones de otras herramientas (llama.cpp/Q4_K_M, GPTQ, AWQ). No disponible.

## Limitaciones y advertencias

- Es una cuantización a 4 bits del modelo base: la fidelidad está cuantificada por el autor (KL 0,0244 en WikiText-2, top-1 92,22 %), lo que implica una degradación perceptible frente a BF16 y especialmente frente a la variante 8-bit (top-1 99,049 %). Si la tarea tolera poca pérdida de calidad, la variante 6 u 8 bits del mismo autor es preferible.
- Restringido a Apple Silicon por MLX; no es portable a GPUs de NVIDIA u otros fabricantes de forma directa.
- No se especifican la longitud de contexto del modelo base ni los idiomas soportados en la información proporcionada; hay que verificar en la ficha de Qwen/Qwen3.5-9B.
- Los metadatos declaran `image-text-to-text`, pero la model card describe los pesos como "text-only": el soporte real de imagen no está confirmado y no se debe asumir.
- Riesgo de alucinación: no hay datos de evaluación de probabilidad de alucinación ni de seguridad. La cuantización añade un riesgo adicional de degradación de razonamiento en problemas sensibles.
- Sesgos: el autor no publica evaluación de sesgos; hereda los de los datos de entrenamiento de Qwen3.5-9B, no disponibles.
- Licencia Apache 2.0: permite uso comercial con obligación de incluir aviso de licencia y NOTICE; los derechos sobre el modelo base original deben verificarse en Qwen/Qwen3.5-9B.
- Descargas y likes indican poca adopción pública (939 descargas, 0 likes); la cuantización procede de un tercero no oficial (Xylolabs) y no del equipo de Qwen.
- El recuento de parámetros está calificado por el propio repositorio como no verificado; no se debe inferir tamaño de pesos o VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-9b-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de soporte (assets Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq/main/
