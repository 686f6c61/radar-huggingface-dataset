# Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo Qwen/Qwen3-4B-Thinking-2507 de Alibaba (version de julio de 2025 con modo de razonamiento). La publica el usuario Xylolabs en Hugging Face y esta disenada para ejecutarse en Apple Silicon mediante la libreria ml-explore/mlx-lm.

El modelo base es un transformer de 4.000 millones de parametros orientado a generacion de texto y conversacion, con capacidad de razonamiento explicito mediante etiquetas think. Esta cuantizacion reduce el peso del repositorio a 2,318 GB (por debajo de 4,5 bits por peso), lo que permite cargarlo en equipos con 16 GB de memoria unificada y mantener un contexto de 32K, algo impracticable con la version BF16.

Su relevancia actual reside en que pone un modelo de razonamiento de 4B al alcance de portatiles Mac sin GPU dedicada, con una perdida de fidelidad medida frente a la referencia BF16 (KL media de 0,0554 en WikiText-2 y 88,86 % de acuerdo top-1). Es una alternativa practica cuando la memoria es el cuello de botella y no se requiere la precision de una cuantizacion de 6 u 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Thinking-2507); no se detalla en la informacion disponible el numero de capas ni la atencion |
| Parametros totales | 4B (segun el nombre del modelo base; no verificados en la ficha) |
| Parametros activos | No aplica (no es MoE en la informacion disponible) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bpw); la familia incluye 3-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion del modelo Qwen3-4B-Thinking-2507, que la model card identifica con el commit `768f209d`. La arquitectura del modelo base es un transformer de 4B parametros con modo "thinking": el modelo emite un bloque de razonamiento delimitado por etiquetas think antes de la respuesta final. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni las tecnicas de alineacion (RLHF/DPO/SFT) aplicadas al modelo base.

La cuantizacion la realiza Xylolabs con su herramientas propias (repositorio tensix-bfp-gptq), y se publica junto a una version de 8 bits como pareja de referencia de mayor fidelidad. La model card reporta metricas de fidelidad frente a BF16: divergencia KL media y acuerdo top-1 en tres conjuntos (WikiText-2, chat y prosa reservada).

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento explicito mediante etiquetas think (modo thinking).
- Razonamiento matemático y de codigo (segun la naturaleza del modelo Qwen3 base; no se detallan tareas concretas en la informacion disponible).
- Instrucciones y seguimiento de conversacion (pipeline text-generation, tag conversational).
- Ejecucion local en Apple Silicon con MLX via mlx-lm.
- Soporte de cuantizacion a 3, 4, 6 y 8 bits dentro de la misma familia de modelos.
- No se declara soporte de tool calling, agentes, vision ni audio en la informacion disponible para esta cuantizacion.

## Casos de uso

- Asistente de razonamiento local en un MacBook Air de 16 GB: el modelo cabe con 32K de contexto y 2,3 GB de pesos, lo que permite mantener un chat de larga duracion con presupuesto de memoria reducido.
- Prototipado de aplicaciones de IA en escritorio sin conexion: se integra con mlx-lm y permite iterar sobre prompts de razonamiento sin depender de APIs en la nube.
- Educacion y tutoria con explicaciones paso a paso: el modo thinking expone el razonamiento intermedio, util para explicar problemas matematicos o logicos.
- Generacion y revision de codigo en local: el modelo base Qwen3-4B cubre tareas de programacion; la cuantizacion 4-bit lo hace viable en portatiles para completar funciones o revisar fragmentos.
- Evaluacion comparativa de cuantizaciones: la model card publica metricas KL y top-1 frente a BF16, 3-bit, 6-bit y 8-bit, lo que permite decidir el equilibrio memoria/fidelidad en un despliegue concreto.
- Procesamiento de documentos largos (hasta 32K tokens): resumenes, extraccion de datos y preguntas sobre textos extensos en local, con la limitacion de una fidelidad menor que la version BF16.
- Demos y pruebas de concepto en entornos con recursos limitados: cuando no es posible cargar el modelo BF16 ni un 8-bit, el 4-bit ofrece una degradacion medida y conocida (KL 0,055 en WikiText-2).

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1), no benchmarks de capacidad como MMLU, HumanEval o GSM8K. No se han publicado resultados de benchmarks de tarea en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (este modelo) | 2,318 | 0,055407 | 88,86 % | 0,061059 | 89,20 % | 0,067007 | 87,63 % | - |
| MLX 8-bit | 4,274 | 0,001442 | 98,27 % | 0,002618 | 98,65 % | 0,001809 | 97,86 % | - |
| MLX 6-bit | 3,269 | 0,003970 | 96,81 % | 0,004281 | 97,10 % | 0,004056 | 96,84 % | 7/7 |
| MLX 3-bit | 2,061 | 0,101756 | 87,28 % | 0,104437 | 87,78 % | 0,087469 | 86,24 % | 7/7 |

## Requisitos de hardware

- Inferencia en Apple Silicon mediante MLX (mlx-lm). No hay soporte declarado para CUDA, vLLM, llama.cpp ni Ollama.
- Memoria unificada: la model card indica que el modelo 4-bit cabe con 32K de contexto en equipos desde 16 GB (MacBook Air, Mac mini), 24 GB, 36 GB, 48 GB, 64 GB, 128 GB y 256 GB.
- Tamano de pesos: 2,318 GB. El repo completo ocupa 2,3 GB.
- No cabe en GPU consumer con CUDA mediante este formato; no se reportan requisitos ni rendimientos en A100, H100 o RTX 4090 en la informacion disponible.
- La version de 8 bits ocupa 4,274 GB y requiere mas memoria unificada; la de 6 bits, 3,269 GB; la de 3 bits, 2,061 GB.
- Latencia y throughput estimados: no disponibles.
- Despliegue recomendado: `mlx_lm.generate --model Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit --prompt "Hello"` (comando de la model card).

## Comparativa con modelos similares

| Modelo | Tamano (GB) | Cuantizacion | Contexto | Licencia | Fidelidad vs BF16 (WikiText-2 KL / top-1) | Formato |
|---|---:|---|---:|---|---|---|
| Xylolabs Qwen3-4B-Thinking-2507-MLX-4bit | 2,318 | 4-bit MLX | 32K | Apache-2.0 | 0,055407 / 88,86 % | MLX safetensors |
| Xylolabs Qwen3-4B-Thinking-2507-MLX-8bit | 4,274 | 8-bit MLX | no disponible | Apache-2.0 | 0,001442 / 98,27 % | MLX safetensors |
| Xylolabs Qwen3-4B-Thinking-2507-MLX-6bit | 3,269 | 6-bit MLX | no disponible | Apache-2.0 | 0,003970 / 96,81 % | MLX safetensors |
| Xylolabs Qwen3-4B-Thinking-2507-MLX-3bit | 2,061 | 3-bit MLX | no disponible | Apache-2.0 | 0,101756 / 87,28 % | MLX safetensors |
| Qwen/Qwen3-4B-Thinking-2507 (BF16) | no disponible | sin cuantizar | 32K | Apache-2.0 | referencia | safetensors |

No se dispone de datos de otros modelos comparables no pertenecientes a esta familia en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida no trivial de fidelidad: KL media de 0,0554 en WikiText-2 y acuerdo top-1 del 88,86 %, frente a 0,0014 y 98,27 % en la version 8-bit. Para tareas sensibles a la precision (matematicas, codigo complejo), conviene valorar 6-bit u 8-bit.
- Solo funciona en Apple Silicon con MLX; no es directamente utilizable en CUDA, vLLM, llama.cpp ni Ollama.
- El modelo base emite etiquetas think durante el razonamiento; los sistemas que consuman su salida deben gestionar ese contenido intermedio (p. ej. ocultarlo al usuario final).
- Idiomas soportados no declarados en la ficha; no se puede garantizar el rendimiento multilingue sin validacion empírica.
- Riesgo de alucinacion inherente a modelos de 4B, potencialmente amplificado por la cuantizacion.
- Sesgos no documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial y modificaciones con atribucion y aviso de cambios; no se imponen restricciones adicionales en la ficha.
- No hay benchmarks de tarea (MMLU, HumanEval, GSM8K) publicados para esta cuantizacion; solo metricas de fidelidad frente a BF16.
- El numero de descargas es bajo (257) y no hay likes; es un artefacto reciente (creado el 3 de diciembre de 2025), por lo que la comunidad de validacion es pequena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Modelo base (BF16): https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Version 8-bit de la misma familia: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos del autor: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit/blob/main/BENCHMARKS.md
