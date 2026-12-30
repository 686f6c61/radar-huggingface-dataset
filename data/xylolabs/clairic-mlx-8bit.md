# Xylolabs/clairic-MLX-8bit

## Resumen

Clairic MLX 8-bit es una conversion cuantizada a 8 bits del modelo Cloudflare/clairic (27B parametros, familia Qwen3.5) realizada por Xylolabs para su ejecucion con MLX y mlx-lm en hardware Apple Silicon. El modelo original esta disenado para transformar un estado (texto o JSON) y un esquema de campos tipados en respuestas estructuradas, con soporte de extraccion, estimacion numerica y prediccion. Esta version concreta elimina la torre de vision y la cabeza de scoring, por lo que es un modelo de solo texto orientado a inferencia local en Mac.

La relevancia de esta variante radica en que permite ejecutar un modelo de 27B en equipos con memoria unificada de Apple, manteniendo una fidelidad alta respecto al modelo BF16 de referencia: la propia model card reporta una divergencia KL media de 0,00100 en WikiText-2 a 512 tokens de contexto y un 98,23% de acuerdo top-1. El repositorio ocupa 28,58 GB y se publica bajo licencia Apache-2.0.

La ficha describe la variante MLX 8-bit, pero se incluyen notas sobre la familia original para contextualizar capacidades y limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (base: Qwen3.8-27B), convertida a MLX para mlx-lm; sin torre de vision ni cabeza de scoring en esta cuantizacion |
| Parametros totales | 27B (modelo base; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (la evaluacion de cuantizacion se hizo a 512 tokens) |
| Tipos de cuantizacion | 8 bits (MLX 8-bit); existe tambien variante 4-bit mixed de 17,83 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

Esta variante es una conversion de Cloudflare/clairic (commit 2c161be5cc) al formato MLX mediante la libreria ml-explore/mlx-lm. Se han eliminado la torre de vision y la cabeza de scoring, de modo que el modelo resultante procesa solo texto y no devuelve las probabilidades de confianza ni las cuantiles propuestas por la cabeza original. El modelo base Clairic se construye sobre Qwen3.8-27B y acepta como entrada un estado textual o JSON, imagenes opcionales y un mapeo de campos con sus especificaciones; las salidas son valores tipados, listas, nulos, estimaciones y trayectorias de prediccion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni innovaciones tecnicas especificas del entrenamiento del modelo base. La cuantizacion 8-bit de Xylolabs se evalua frente al modelo BF16 de solo texto con 512 tokens de contexto, midiendo divergencia KL media y acuerdo top-1 en WikiText-2, chat y un conjunto held-out. La variante 4-bit mixed de la misma casa sirve como punto de comparacion de compactacion y perdida de precision.

## Capacidades

- Generacion de texto en espanol e ingles tecnicamente, con el modelo base orientado a tareas de extraccion y generacion estructurada.
- Extraccion de campos tipados a partir de un estado textual o JSON y un esquema de campos (texto, numero, fecha, listas, nulos).
- Estimacion numerica con rutas y cuantiles opcionales en el modelo base; en esta variante MLX no hay cabeza de scoring ni modulo de vision.
- Prediccion de series con horizonte e intervalo configurable en el modelo base.
- Lectura de imagenes y documentos PDF en el modelo base; **no disponible en esta variante** por haber eliminado la torre de vision.
- Tool calling y function calling: no documentado de forma especifica; el modelo base se usa con restricciones de esquema mediante xgrammar, pero no se describe un protocolo de funcionamiento de agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "thinking" formal: no documentado.

## Casos de uso

- Extraccion de datos de facturas y recibos: en el modelo base se pasa el texto de la factura y un esquema de campos (proveedor, total, fecha, lineas) y se obtienen valores tipados; en esta variante MLX se usaria sobre el texto ya extraido por OCR.
- Automatizacion de formularios y CRM: parseo de correos o transcripciones a campos estructurados (cliente, importe, fecha) usando el modelo como extractor de esquemas con `mlx_lm.generate` en local.
- Clasificacion y normalizacion de registros: conversion de texto libre en JSON conforme a un esquema predefinido, aprovechando la fidelidad del 8-bit (98,45% de acuerdo top-1 en held-out).
- Prototipado en portatiles Apple Silicon: ejecucion local de un modelo 27B sin GPU dedicada, util para iterar prompts y esquemas antes de desplegar en servidor.
- Generacion asistida de informes estructurados: transformacion de notas o estados en JSON con campos validables por un parser posterior.
- Analisis de series temporales simple: en el modelo base, dada una secuencia historica, solicitar estimaciones y predicciones con cuantiles; en esta variante MLX las predicciones son texto, no salida con cuantiles.
- Servicio interno de bajo coste: despliegue en Mac Studio o similares con memoria unificada, usando mlx-lm como runtime, reduciendo coste frente a GPU en cloud.
- Evaluacion de precision de cuantizacion: uso como referencia 8-bit para estudiar el compromiso tamano-precision frente a la variante 4-bit mixed del mismo autor.

## Benchmarks y rendimiento

La model card publica mediciones de fidelidad frente al modelo BF16 de solo texto a 512 tokens de contexto:

| Variante | Tamano | WikiText-2 KL | Top-1 WikiText-2 | Chat KL | Top-1 chat | Held-out KL | Top-1 held-out |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,00100 | 98,23% | 0,00946 | 97,86% | 0,00105 | 98,45% |
| Xylolabs MLX 4-bit mixed | 17,83 GB | 0,01214 | 94,77% | 0,07919 | 91,51% | 0,02863 | 94,41% |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- El repositorio ocupa 28,58 GB, por lo que se necesita memoria unificada o VRAM suficiente para cargar los pesos mas el trabajo temporal de inferencia; como referencia practica, planificar al menos unos 32 GB de memoria unificada en Apple Silicon para esta variante de 8 bits.
- GPUs recomendadas: no hay lista oficial para esta variante; para las versiones originales en PyTorch, el modelo base se describe para CUDA (`device="cuda"`), y se necesitarian GPUs de 40-80 GB (A100 80GB, H100) para BF16. Para esta variante MLX, el objetivo son equipos Apple Silicon: M2 Max/Ultra, M3 Max/Ultra y M4 Max/Ultra con 32 o mas GB de memoria unificada.
- No cabe en GPU de consumo con menos de 24-32 GB en su variante 8-bit; la variante 4-bit mixed (17,83 GB) puede entrar en GPUs de 24 GB en su version multimedia original, pero esta build normal se orienta a MLX.
- Opciones de despliegue: `mlx-lm` (0.32.2 segun la propia guia), `mlx_lm.generate`, y el runtime MLX de Apple; no se han publicado instrucciones para vLLM, llama.cpp, Ollama o TGI con estos pesos MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/clairic-MLX-8bit | 27B (base) | No disponible | MLX safetensors | Apache-2.0 | Hugging Face (descargas reportadas: 410) |
| Xylolabs/clairic-MLX-4bit | 27B (base) | No disponible | MLX safetensors | Apache-2.0 | Hugging Face |
| Cloudflare/clairic | 27B | No disponible | PyTorch/Transformers | Apache-2.0 | Hugging Face |
| Cloudflare/clairic-flash | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La alternativa mas directa es la variante 4-bit mixed de Xylolabs: reduce el tamano de 28,58 GB a 17,83 GB con un coste medible en precision (KL 0,01214 frente a 0,00100 en WikiText-2). Frente a Cloudflare/clairic, la build 8-bit es solo texto sin torre de vision ni cabeza de scoring. No se dispone de datos de modelos comparables de terceros en la misma categoria.

## Limitaciones y advertencias

- Esta variante pierde capacidades respecto al modelo original: no incluye torre de vision ni cabeza de scoring, por lo que no procesa imagenes ni devuelve probabilidades de confianza o cuantiles.
- La evaluacion de cuantizacion se hace a 512 tokens de contexto; el comportamiento a contextos largos no esta documentado.
- El modelo es un extractor estructurado; fuera de tareas de extraccion/estimacion/prediccion su utilidad general esta menos documentada.
- Riesgo de alucinacion en valores extraidos: la salida debe validarse contra el esquema y, si es critico, con reglas posteriores.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; la model card no especifica cobertura multilingue.
- Restricciones legales: licencia Apache-2.0, permite uso comercial con cumplimiento de la licencia y NOTICE; no se especifican restricciones adicionales para este build.
- En produccion: esta build MLX esta pensada para Apple Silicon; en infraestructura con GPU NVIDIA habria que usar el modelo base en PyTorch/Transformers o convertir los pesos.
- La ficha no puede confirmar el recuento de parametros activos ni la arquitectura exacta del build; el identificador de tags indica `qwen3_5` y el modelo base es Qwen3.8-27B.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/clairic-MLX-8bit
- Variante 4-bit mixed: https://huggingface.co/Xylolabs/clairic-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Modelo Clairic Flash: https://huggingface.co/Cloudflare/clairic-flash
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Libreria MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/clairic-mlx-8bit/
- Repositorio de Xylolabs tensix-bfp-gptq (logos): https://github.com/XylolabsInc/tensix-bfp-gptq
