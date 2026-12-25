# Xylolabs/Raon-1-mini-MLX-8bit

## Resumen

Raon-1-mini-MLX-8bit es una cuantización en 8 bits, en formato MLX, del modelo KRAFTON/Raon-1-mini, publicada por Xylolabs para su ejecución en Apple Silicon a través de la librería `mlx-lm`. El modelo base es un transformer de tipo mezcla de expertos (MoE) orientado a generación de texto y conversación, con soporte para coreano e inglés, y hereda del original la capacidad de razonamiento con etiquetas think.

La versión cuantizada ocupa 30,60 GB en el repositorio y se distribuye en safetensors compatibles con MLX, lo que la hace adecuada para inferencia local en equipos con memoria unificada de Apple. La cuantización a 8 bits mantiene una divergencia KL muy baja frente a los pesos MXFP8 de referencia de KRAFTON dequantizados a BF16 (0,009532 en WikiText-2 y 0,003637 en el conjunto held-out), lo que la convierte en una opción práctica cuando se busca fidelidad casi idéntica al original con menos memoria.

Su relevancia actual radica en que ofrece una alternativa de despliegue en macOS sin necesidad de GPU NVIDIA, manteniendo licencia Apache 2.0 y compatibilidad directa con `mlx-lm` para generación y chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según la etiqueta del repositorio; detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits en formato MLX (existe también una variante MLX 4-bit de Xylolabs) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`mlx`, `quantized`) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini emplea una arquitectura de mezcla de expertos, según la etiqueta `moe` del repositorio, aunque la model card de esta cuantización no detalla el número de expertos, la dimensión de las capas ni la composición del conjunto de entrenamiento. Xylolabs ha realizado la conversión de los pesos originales a MLX en precisión de 8 bits; el código de carga (`raon_mlx_model.py`) es de KRAFTON y se incluye con sus avisos en `NOTICE`.

No se dispone de información sobre el número de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas específicas más allá de la propia cuantización. La model card indica que el modelo "piensa por defecto", lo que implica un modo de razonamiento con etiquetas think que puede desactivarse mediante la opción de configuración `enable_thinking: false` en la plantilla de chat.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Modo de razonamiento con etiquetas think activado por defecto; puede desactivarse para respuestas directas.
- Compatibilidad con `mlx-lm` para generación (`mlx_lm.generate`) y chat interactivo (`mlx_lm.chat`).
- Ejecución local en Apple Silicon mediante MLX.
- Soporte para cuantización en 8 bits con alta fidelidad respecto a los pesos MXFP8 de referencia.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo se ejecuta con `mlx-lm` directamente sobre memoria unificada, permitiendo generar texto y mantener conversaciones sin GPU NVIDIA ni servicios en la nube.
- Chat interactivo en escritorio: con `mlx_lm.chat` se puede emplear como asistente conversacional bilingüe coreano-inglés en un entorno local.
- Razonamiento con modo think controlable: activando o desactivando etiquetas think según se necesite análisis paso a paso o respuestas directas de baja latencia.
- Evaluación de cuantizaciones: la tabla de divergencia KL frente a los pesos MXFP8 permite comparar la 8-bit frente a la 4-bit en tareas de WikiText-2, chat y held-out, útil para decidir el equilibrio tamaño/fidelidad.
- Documentación y generación de texto en inglés y coreano: el soporte bilingüe permite redactar y traducir contenido entre ambos idiomas en local.
- Integración en pipelines de agentes de código: la model card incluye un prompt de arranque para que un agente de programación ejecute el modelo con `mlx-lm`, facilitando pruebas automatizadas del modelo en entornos de desarrollo.

## Benchmarks y rendimiento

Xylolabs publica métricas de divergencia KL y acuerdo top-1 respecto a los pesos MXFP8 de KRAFTON dequantizados a BF16:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 30,60 GB | 0,009532 | 95,42% | 0,004958 | 96,55% | 0,003637 | 96,47% |
| Xylolabs MLX 4-bit | 19,903927 GB | 0,044341 | 91,510% | 0,014744 | 94,235% | 0,013776 | 93,902% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Repositorio de 30,60 GB en pesos MLX 8-bit; el modelo requiere memoria unificada suficiente para cargar los pesos más el espacio de activaciones y contexto.
- Diseñado para Apple Silicon con MLX; no se documentan requisitos para GPU NVIDIA.
- No cabe en GPUs de consumo con VRAM limitada (por ejemplo, tarjetas de 24 GB) por el tamaño de los pesos; sí es apto para Mac con memoria unificada de 64 GB o superior, aunque la cifra exacta de VRAM necesaria no está disponible.
- Opciones de despliegue: `mlx-lm` (versiones indicadas en la model card: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.1`), con los comandos `mlx_lm.generate` y `mlx_lm.chat`, en ambos casos con `--trust-remote-code`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | KL WikiText-2 | Top-1 WikiText-2 | Licencia |
|---|---:|---|---:|---:|---|
| Xylolabs/Raon-1-mini-MLX-8bit | 30,60 GB | 8-bit MLX | 0,009532 | 95,42% | Apache 2.0 |
| Xylolabs/Raon-1-mini-MLX-4bit | 19,903927 GB | 4-bit MLX | 0,044341 | 91,510% | Apache 2.0 |
| KRAFTON/Raon-1-mini (base, MXFP8 dequantizado a BF16) | No disponible | MXFP8/BF16 | Referencia | Referencia | Apache 2.0 (según el repositorio) |

No se dispone de comparativas con modelos de otros autores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre coreano e inglés; no se documenta soporte de otros idiomas.
- No se dispone de longitud de contexto ni de número de parámetros verificados; el tamaño de pesos no debe usarse para inferir el número de parámetros.
- La cuantización introduce una pequeña pérdida de fidelidad frente a los pesos MXFP8 de referencia, cuantificada en la tabla de KL.
- El modo de razonamiento está activado por defecto, lo que puede aumentar la latencia y el consumo de tokens si no se desactiva con `enable_thinking: false`.
- La ejecución requiere `--trust-remote-code` y el código de carga es de KRAFTON, no de Xylolabs; conviene revisar `NOTICE` antes de desplegar en producción.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y de terceros.
- No se documentan sesgos conocidos, riesgo de alucinación ni evaluaciones de seguridad en la información disponible.
- Orientado a MLX, por lo que no es directamente utilizable en vLLM, llama.cpp u otros motores sin una conversión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-mini-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs (assets y código de referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit/blob/main/BENCHMARKS.md
