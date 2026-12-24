# Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit

## Resumen

Sophon-Realtime-32B-Flash-MLX-4bit es una cuantizacion en 4 bits para Apple MLX de Sophon-Realtime-32B-Flash-BF16, un modelo de 32B parametros de la familia Qwen3 (segun las etiquetas del repositorio) publicado originalmente por adventists-ai y cuantizado por Xylolabs. El modelo esta disenado para generacion de texto conversacional en tiempo real y se distribuye en formato MLX con pesos safetensors, orientado a ejecucion local en hardware Apple Silicon con memoria unificada.

La relevancia de esta version radica en su compresion: pasa de un BF16 de ~64 GB a 18,98 GB mediante cuantizacion mixta de 4, 6 y 8 bits con escalas y sesgos en BF16, manteniendo el contexto operativo de 32K y una fidelidad muy alta frente al modelo de referencia (94,64% de acuerdo top-1 en WikiText-2). Esto permite ejecutar un modelo de 32B en MacBooks de 36 GB, lo que resulta practico para desarrolladores que despliegan asistentes locales sin GPU dedicada.

El repositorio lleva creado desde el 3 de diciembre de 2026 y actualizado el 23 de diciembre de 2026, con 289 descargas y una licencia Apache-2.0. Existe una variante paralela en 8 bits (34,81 GB) para entornos con mas memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (segun tags) |
| Parametros totales | 32B (denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (contexto operativo indicado en la tabla de hardware) |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixta con escalas y sesgos en BF16, grupos de 64 (mixed affine g=64) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX + safetensors |

## Arquitectura y entrenamiento

El modelo base es Sophon-Realtime-32B-Flash-BF16 (commit 9a08b689), de adventists-ai, etiquetado como Qwen3. No se dispone de informacion detallada sobre composicion del dataset, numero de tokens de entrenamiento ni procedimientos de ajuste (RLHF/DPO) en la informacion proporcionada. La nomenclatura "Realtime" sugiere orientacion a generacion conversacional en streaming, si bien la model card no detalla mecanismos especificos.

La cuantizacion aplicada por Xylolabs es el elemento tecnico diferencial: usa precisiones mixtas (4-bit, 6-bit y 8-bit) seleccionadas por observacion (OBS), con escalas y sesgos en BF16 y tamano de grupo 64. Este esquema reduce el repositorio a 18,98 GB, aproximadamente un 30% del BF16, con una perdida medida muy contenida.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Orientado a respuestas en tiempo real (nombrado "Realtime").
- Ejecucion local en Apple Silicon via MLX.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Soporte multilingue no confirmado (campo de idiomas vacio).

## Casos de uso

- Asistentes conversacionales locales en macOS: integracion en aplicaciones de escritorio que invocan `mlx_lm.generate` o el servidor de `mlx-lm`, con 32K de contexto para mantener historiales largos en una MacBook Pro de 36 GB o superior.
- Prototipado de producto en equipos sin GPU: desarrolladores que necesitan evaluar un modelo de 32B en un Mac mini o Mac Studio sin infraestructura cloud, aprovechando que los 18,98 GB caben en 48 GB de memoria unificada.
- Generacion de texto en entornos con privacidad estricta: al ejecutarse integramente en local, sirve para resumir documentos o redactar contenido sobre datos sensibles sin salida a la nube.
- Evaluacion comparativa de cuantizaciones: con metricas KL y top-1 publicadas frente a BF16, resulta util para investigar el impacto de cuantizacion mixta en modelos de 32B antes de decidir entre la version 4-bit y la 8-bit.
- Chatbots de documentacion interna: cargar el modelo con 32K de contexto y alimentarlo con manuales o bases de conocimiento para responder consultas internas sin conexion.
- Investigacion de rendimiento MLX: servir como referencia reproducible en benchmarks de decodificacion en Apple Silicon, ya que la model card incluye curvas de KL y acuerdo top-1.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (KL media y acuerdo top-1 frente al BF16 en WikiText-2 y prosa reservada). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 18,98 GB | 0,019234 | 94,64% | 0,013142 | 95,30% |
| Xylolabs MLX 8-bit | 34,81 GB | 0,001346 | 98,54% | 0,000927 | 98,88% |

## Requisitos de hardware

- Memoria unificada: la model card indica compatibilidad con 36, 48, 64, 128 y 256 GB de memoria unificada en MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra, en todos los casos con contexto de 32K.
- Tamano del repositorio: 19,0 GB, coherente con los 18,98 GB citados; se necesita margen adicional para KV cache y overhead de runtime.
- No cabe en GPUs NVIDIA/AMD convencionales sin portar los pesos MLX; el formato esta dirigido a Apple Silicon.
- Opciones de despliegue: `mlx_lm.generate` (linea de comandos) y `ml-explore/mlx-lm` en Python; tambien disponible una guia de ejecucion en modelzoo.xylolabs.com. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Sophon-Realtime-32B-Flash-MLX-4bit | 18,98 GB | 32K | Apache-2.0 | Hugging Face (MLX) | KL 0,0192, top-1 94,64% |
| Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit | 34,81 GB | 32K | Apache-2.0 | Hugging Face (MLX) | KL 0,001346, top-1 98,54% |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 | no disponible | no disponible | no disponible | Hugging Face | Referencia BF16 original |
| Otros modelos de 32B comparables | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion |

## Limitaciones y advertencias

- La cuantizacion introduce deriva measurable: top-1 de 94,64% en WikiText-2 frente al BF16; tareas sensibles a precision pueden degradarse.
- El recuento de parametros del repositorio esta marcado como no verificado; no debe inferirse VRAM o tamano efectivo a partir de la denominacion "32B".
- No se han documentado idiomas soportados ni sesgos conocidos.
- No hay datos publicados de rendimiento en tareas (razonamiento, codigo, matematicas); la unica evidencia es de fidelidad de cuantizacion.
- Requiere Apple Silicon y la libreria MLX; no es directamente utilizable en stacks de despliegue estandar en Linux con GPU.
- Licencia Apache-2.0 permite uso comercial con atribucion, pero la model card no ofrece informacion sobre datos de entrenamiento ni implicaciones de copyright del modelo base.
- La orientacion "Realtime" no viene acompanada de metricas de latencia o streaming verificables.

## Enlaces

- Repositorio: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit
- Modelo base BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Variante 8-bit: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-32b-flash-mlx-4bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion (Tensix): https://github.com/XylolabsInc/tensix-bfp-gptq
