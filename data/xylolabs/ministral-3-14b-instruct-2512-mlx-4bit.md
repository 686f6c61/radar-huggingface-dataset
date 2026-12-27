# Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit

## Resumen

Ministral-3-14B-Instruct-2512-MLX-4bit es una cuantizacion en 4 bits en formato MLX del modelo Mistral-3-14B-Instruct-2512-BF16 de Mistral AI, publicada en diciembre de 2026 por Xylolabs. El modelo base es un transformer de 14 000 millones de parametros orientado a generacion de texto, conversacion e instrucciones, y esta cuantizacion lo reduce a un repositorio de 7,8 GB para ejecutarse en Apple Silicon (chips M1 a M4 Ultra) mediante el framework mlx-lm.

Xylolabs aplica una cuantizacion mixta 4-bit/6-bit/8-bit con cuantizacion de observacion (OBS) y agrupacion affine de tamano 64, manteniendo las normas, escalas y sesgos en BF16. Sobre el conjunto de evaluacion de referencia (WikiText-2 y texto mantenido fuera de entrenamiento), el 4-bit logra un acuerdo de top-1 del 91,38% en WikiText-2 y del 92,43% en el conjunto held-out respecto al modelo BF16, con una divergencia KL media de 0,028965 y 0,023139 respectivamente.

La relevancia practica es la de una cuantizacion para portatiles y equipos Apple Silicon con entre 16 y 24 GB de memoria unificada, que pueden ejecutar el modelo con una ventana de contexto de 32K, algo que el modelo BF16 no permite en esos mismos equipos. Licencia Apache 2.0, lanzada bajo cuenta de autor de terceros (Xylolabs) sobre modelos de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (mistral3, llama-like decoder-only) |
| Parametros totales | ~14B (nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Cuantizacion mixta 4-bit/6-bit/8-bit, affine g=64, OBS; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible (la model card no detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 7,8 GB) |

## Arquitectura y entrenamiento

El modelo base es Mistral-3-14B-Instruct-2512-BF16, un transformer decoder-only de la familia Mistral (etiqueta `mistral3` en Hugging Face) con 14B de parametros en BF16. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo RLHF/DPO, por lo que esos datos deben consultarse en la ficha del modelo base de Mistral AI.

Esta publicacion en concreto es una cuantizacion post-entrenamiento para MLX, sin reentrenamiento. Xylolabs emplea un esquema mixto con bit-width variable (4/6/8 bits) por capa o modulo, con observacion temporal (OBS) para minimizar la perdida de precision, agrupacion affine de tamano 64 y parametros de normalizacion en BF16. El modelo se distribuye con la libreria `mlx` y el runtime `mlx-lm`; no incluye GGUF ni safetensors en el formato estándar de PyTorch/vLLM.

## Capacidades

- Generacion de texto en modo instructivo (conversacional), segun la model card y la etiqueta `text-generation`.
- Ejecucion local en Apple Silicon via `mlx-lm` (chips M1/M2/M3/M4 y variantes Pro/Max/Ultra).
- Soporte de contexto largo: hasta 32K tokens segun la tabla de hardware.
- Compatible con el flujo de agentes de codigo sugerido por el autor mediante prompt de instruccion al agente (quickstart con un agente tipo Claude Code/Cursor).
- Cuantizacion mixta 4-bit/6-bit/8-bit orientada a preservar fidelidades top-1 y KL frente al BF16.
- Capacidades adicionales como tool calling, function calling, modo thinking, vision o audio: no figuran en la informacion proporcionada para el modelo base ni para la cuantizacion.

## Casos de uso

- Asistentes de codigo locales en MacBook Pro con 24 GB o mas: el modelo cabe con contexto de 32K y se invoca desde `mlx-lm` sin necesidad de servidor remoto.
- Prototipado de aplicaciones conversacionales en Apple Silicon: cuantizacion 4-bit (7,8 GB) permite ejecutar el modelo en MacBook Air de 16 GB, reduciendo el coste frente a una API en la nube.
- Complemento offline con privacidad de datos: todo el procesamiento ocurre en local, sin envio de prompts a terceros, adecuado para documentos sensibles.
- Evaluacion comparativa de calidad de cuantizacion: la model card ofrece metricas KL y top-1 frente al BF16, util para decidir entre el 4-bit (7,8 GB) y el 8-bit (14,35 GB) segun memoria disponible.
- Generacion de texto por lotes en Mac Studio: con 128 o 256 GB de memoria unificada se pueden servir varias instancias del modelo en paralelo con el runtime `mlx-lm`.
- Integracion en pipelines de agentes de codigo: el autor propone un quickstart para que un agente de codigo ejecute el modelo directamente a traves de `mlx_lm.generate`, util como backend local en flujos de desarrollo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). El autor si publica metricas de fidelidad frente al modelo BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 7,82 GB | 0,028965 | 91,38% | 0,023139 | 92,43% |
| Xylolabs MLX 8-bit | 14,35 GB | 0,013054 | 95,48% | 0,007901 | 96,58% |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB en MacBook Air o Mac mini; 24 GB en MacBook Pro o Mac mini; 36 GB en MacBook Pro; 48 GB en MacBook Pro o Mac mini; 64 GB en MacBook Pro o Mac Studio; 128 GB en Mac Studio; 256 GB en Mac Studio Ultra. En todos los casos, contexto de 32K.
- VRAM estimada: no disponible (la model card solo describe memoria unificada de Apple Silicon; el repositorio ocupa 7,8 GB).
- GPU recomendadas: chips Apple Silicon de las familias M y variantes Pro/Max/Ultra; no hay indicacion de soporte en GPU NVIDIA ni AMD.
- Consumer GPU: solo Apple Silicon con memoria unificada suficiente; no hay soporte declarado para GPUs de consumo tipo RTX.
- Opciones de despliegue: `mlx-lm` (libreria `mlx`), con el comando `mlx_lm.generate --model Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit --prompt "Hello"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Tamano |
|---|---:|---:|---|---|---:|
| Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit | 14B nominales | 32K | MLX (safetensors, 4-bit) | Apache 2.0 | 7,82 GB |
| Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit | 14B nominales | 32K | MLX (safetensors, 8-bit) | Apache 2.0 | 14,35 GB |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible en la informacion | BF16 (safetensors) | Apache 2.0 (segun el modelo base) | no disponible |

No hay en la informacion proporcionada una comparativa con alternativas de otros autores (Family de Mistral 3, Gemma, Qwen, etc.) en cuantizacion equivalente; se indica como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; deben consultarse en la ficha del modelo base de Mistral AI.
- Riesgo de alucinacion: no se ofrecen evaluaciones de factuality en la model card. La cuantizacion 4-bit introduce una perdida de fidelidad medida (91,38% top-1 en WikiText-2) que puede agravar errores en tareas de razonamiento largo.
- Limitaciones de contexto o idioma: el contexto maximo practico parece ser 32K segun la tabla de hardware; los idiomas soportados no estan documentados. Conviene validar el comportamiento multilingue sobre el modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, siempre que se respete el aviso de licencia y las atribuciones del proyecto Mistral AI y de Xylolabs.
- Caveats para produccion: el modelo se distribuye unicamente para MLX y Apple Silicon. No hay soporte declarado para GPU NVIDIA, CUDA, vLLM, Ollama o llama.cpp; el despliegue en servidores Linux con GPU implica convertir o re-cuantizar el modelo base. Los benchmarks publicados son de fidelidad frente al BF16, no de tareas de la familia MMLU/HumanEval, por lo que no permiten concluir calidad consistente en codigo o matematicas.
- La cuantizacion 4-bit tiene un OK top-1 del 91% en WikiText-2 frente al BF16; si la aplicacion exige precision alta, el 8-bit (14,35 GB) casi elimina la brecha con un 95,48% de top-1 y KL de 0,013.

## Enlaces

- Repositorio principal: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-mlx-4bit/
- Runtime MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks del autor: ./BENCHMARKS.md (en el repositorio de Hugging Face)
