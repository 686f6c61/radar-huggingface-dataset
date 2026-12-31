# Xylolabs/Qwen3.5-27B-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-27B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen3.5-27B, publicada por Xylolabs y pensada para su ejecucion con mlx-lm en Apple Silicon. El repositorio incluye pesos en formato MLX/safetensors y una evaluacion de fidelidad frente al modelo original en BF16. Segun la model card, el modelo presenta una fidelidad del 98,6% de acuerdo Top-1 con BF16 y una divergencia KL media de 0,0013.

El modelo base Qwen3.5-27B es un modelo multimodal image-text-to-text de aproximadamente 27B parametros, con licencia Apache 2.0. La cuantizacion de Xylolabs ocupa 29,080 GB de pesos y esta optimizada para ejecutarse con 32K de contexto en 48 GB de memoria unificada. Es especialmente relevante para desarrolladores que quieren desplegar un modelo Qwen3.5 de gran tamano en equipos Mac con memoria unificada, manteniendo una fidelidad muy alta respecto al modelo BF16 original.

La arquitectura, datos de entrenamiento, ventana de contexto completa e idiomas soportados del modelo base no se detallan en la informacion proporcionada, por lo que se indican como "no disponible" en los campos correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-27B) |
| Parametros totales | No disponible (el recuento de parametros no ha sido verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (segun la model card, cabe con 32K de contexto en 48 GB de memoria unificada) |
| Tipos de cuantizacion | MLX 8 bits (tags: mlx, quantized, 8-bit); el repositorio tambien menciona versiones de 3, 4 y 6 bits de Xylolabs |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (apache-2.0) |
| Formato de pesos | MLX / safetensors (formato para mlx-lm) |
| Tamano del repositorio | 29,1 GB |
| Tamano de los pesos | 29,080 GB |
| Modelo base | Qwen/Qwen3.5-27B |
| Libreria | mlx-lm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3.5-27B ni sobre sus datos de entrenamiento, composicion del dataset o proceso de alineacion (RLHF/DPO) en la informacion proporcionada. El modelo base es un modelo multimodal de tipo image-text-to-text, disenado para conversacion y con soporte de entrada de texto e imagenes.

En cuanto a la cuantizacion, este repositorio contiene pesos de 8 bits generados por Xylolabs para mlx-lm. Segun la model card, la cuantizacion mantiene una fidelidad del 98,6% de acuerdo Top-1 con BF16 y una divergencia KL media de 0,0013, evaluada sobre WikiText-2, conversaciones y prosa reservada. La model card menciona tambien soporte para MTP (multi-token prediction) en oMLX 0.8.6rc1 o posterior, activable mediante la configuracion `mtp_enabled = true`.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento multimodal image-text-to-text (entrada de imagenes y texto).
- Capacidades de razonamiento y codigo heredadas del modelo base Qwen3.5-27B (no detalladas en la model card).
- Soporte de agentes: la model card incluye instrucciones para integrar el modelo en agentes de programacion.
- Decodificacion con MTP (multi-token prediction) en oMLX, activable por configuracion.
- Idiomas y capacidades adicionales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado en formato MLX y se ejecuta con mlx-lm en equipos Mac con 48 GB de memoria unificada, sirviendo 32K de contexto con 29,080 GB de pesos.
- Asistencia de programacion en local: la model card proporciona un prompt para que un agente de programacion descargue y ejecute el modelo con mlx-lm, lo que facilita su integracion en flujos de desarrollo sin depender de la nube.
- Procesamiento de documentos e imagenes: al ser un modelo image-text-to-text, permite tareas de comprension de imagenes combinadas con texto, como extraccion de informacion o descripcion de contenido visual.
- Despliegue de servidor local con oMLX: la model card documenta el uso de `omlx serve --model-dir ./models`, adecuado para servir el modelo a traves de una API local en un Mac.
- Evaluacion de cuantizaciones: el repositorio incluye datos comparativos de 3, 4, 6 y 8 bits, util para decidir el equilibrio entre tamano y fidelidad en un entorno concreto.
- Conversacion general con contexto largo: los 32K de contexto permitidos en 48 GB de memoria unificada habilitan conversaciones con historiales extensos en local.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la fidelidad de la cuantizacion frente al modelo BF16:

| Version | Tamano (GB) | Mean KL | Mean Top-1 |
|---|---:|---:|---:|
| Xylolabs 3-bit | 11,990 | 0,0741 | 89,0% |
| Xylolabs 4-bit | 15,995 | 0,0171 | 94,4% |
| Xylolabs 6-bit | 22,998 | 0,0021 | 98,2% |
| Xylolabs 8-bit | 29,080 | 0,0013 | 98,6% |

Segun la model card, las versiones 3-bit y 4-bit estan por debajo de 4,5 bits por peso. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos de 29,080 GB caben con 32K de contexto en 48 GB de memoria unificada, segun la model card.
- Entorno recomendado: Apple Silicon con MLX y mlx-lm; no se indica soporte CUDA en la informacion disponible.
- GPU recomendadas: no disponible; el proposito del repositorio es la ejecucion en memoria unificada de Apple Silicon.
- Cabe en GPU consumer: no disponible; el formato MLX esta orientado a Apple Silicon, no a GPUs NVIDIA consumer.
- Opciones de despliegue: mlx-lm y oMLX (a partir de 0.8.6rc1 para MTP).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-8bit | no disponible (base 27B) | 32K (en 48 GB) | MLX 8 bits | Apache 2.0 | Hugging Face, 339 descargas |
| Xylolabs/Qwen3.5-27B-MLX-6bit | no disponible (base 27B) | no disponible | MLX 6 bits | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-27B-MLX-4bit | no disponible (base 27B) | no disponible | MLX 4 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-27B (base) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de comparativa con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida pequena pero real de fidelidad: 98,6% de acuerdo Top-1 y KL media de 0,0013 frente a BF16.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- El modelo esta empaquetado para mlx-lm y Apple Silicon; no hay informacion sobre soporte en CUDA, vLLM, llama.cpp ni Ollama.
- Riesgo de alucinacion: no se han publicado evaluaciones de generacion en la informacion disponible; como modelo de lenguaje, existe riesgo de alucinacion inherente.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponibles; no se puede garantizar el comportamiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben cumplirse las condiciones de la licencia y las del modelo base.
- El soporte de MTP requiere oMLX 0.8.6rc1 o posterior; en versiones anteriores no estaria disponible.
- El contexto de 32K esta condicionado a disponer de 48 GB de memoria unificada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-27b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (assets y proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit/blob/main/BENCHMARKS.md
- Versiones alternativas: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit, https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit, https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
