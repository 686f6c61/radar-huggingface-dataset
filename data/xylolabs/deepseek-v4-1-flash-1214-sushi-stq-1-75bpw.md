# Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw es un empaquetado cuantizado del modelo multimodal DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek AI) publicado por Xylolabs. Se trata de una cuantizacion extrema de 1,75 bits por peso en formato Sushi STQ con codificacion trellis, disenada especificamente para Macs con Apple Silicon de 128 a 192 GB de memoria unificada, con un consumo residente en RAM de 119,8 GiB y los pesos FP8 "Engram" transmitidos en streaming desde SSD.

El modelo base es un modelo image-text-to-text conversacional de la familia DeepSeek V4.1, con capacidad de vision en BF16 y un componente de decodificacion especulativa denominado DSpark de tres etapas. La relevancia de este empaquetado radica en que permite ejecutar un modelo de gran escala en hardware de consumo de gama alta (Mac Studio y MacBook Pro con Apple Silicon) reduciendo el peso a 331,71 GB en disco, muy por debajo de los requisitos del modelo original en precision completa.

La licencia es MIT, lo que facilita el uso comercial, y el repositorio acumula 43.674 descargas desde su publicacion en diciembre de 2026. El pack requiere descargar adicionalmente dos shards del modelo upstream (203,07 GB) para el componente Engram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificacion especulativa DSpark de 3 etapas; cuantizacion trellis STQ |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir el tamano de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Sushi STQ 1,75 bpw (trellis); variantes adicionales del mismo autor: GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-2.7bpw, Basalt |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (pack trellis STQ) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una version evolucionada de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, con arquitectura transformer multimodal capaz de procesar imagenes y texto. El empaquetado de Xylolabs aplica una cuantizacion trellis STQ de 1,75 bits por peso, una compresion agresiva que reduce el modelo a 331,71 GB en disco manteniendo un consumo residente de 119,8 GiB en RAM.

El pack incorpora dos componentes tecnicos destacables: un modulo de vision en BF16 sin cuantizar y un mecanismo de decodificacion especulativa DSpark de tres etapas. Los pesos FP8 del componente Engram (dos shards de 203,07 GB en total) no se cuantizan y se transmiten en streaming desde SSD durante la inferencia, lo que exige almacenamiento rapido y reduce la huella en memoria a costa de latencia de acceso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes y texto (pipeline image-text-to-text) con vision en BF16.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base DeepSeek V4.1).
- Decodificacion especulativa DSpark de tres etapas para acelerar la generacion.
- Ejecucion en Apple Silicon con memoria unificada de 128 a 192 GB.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac Studio o MacBook Pro de gama alta: el pack esta disenado para ejecutarse con la herramienta sushi en equipos Apple Silicon de 128 a 192 GB, permitiendo usar un modelo de gran escala sin GPU dedicada ni servidores en la nube.
- Prototipado de aplicaciones multimodales en local: el pipeline image-text-to-text permite experimentar con entrada de imagenes y texto en un entorno de desarrollo personal, sin costes de API.
- Analisis de documentos con imagenes en entornos con requisitos de privacidad: al ejecutarse integramente en local, los datos no salen del equipo, lo que resulta adecuado para documentos sensibles.
- Investigacion sobre cuantizacion extrema: el pack sirve como referencia reproducible para estudiar el impacto de la cuantizacion a 1,75 bpw frente al modelo original, con metricas de divergencia KL publicadas.
- Evaluacion de decodificacion especulativa: los desarrolladores pueden medir el rendimiento de DSpark de tres etapas en Apple Silicon frente a otros formatos del mismo autor (GGUF, MLX, NVFP4).
- Despliegue en flujos de trabajo de agentes de codigo: la model card incluye un prompt de inicio rapido para agentes de programacion que configuran la ejecucion con sushi de forma automatica.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion medidas en 2x NVIDIA H200 frente a la referencia FP8/MXFP4 del modelo upstream, sobre WikiText-2, chat y texto held-out (8.176 tokens predichos por split, 40 prompts greedy):

| Pack | Tamano | Residente | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-1.75bpw | 331,71 GB | 119,8 GiB | 0,285300 | 84,21% | 0,162303 | 82,63% | 0,172852 | 82,91% | 40/40 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 128 a 192 GB en Apple Silicon, con 119,8 GiB residentes en RAM.
- Almacenamiento: 331,71 GB para el pack, mas 203,07 GB adicionales de los dos shards Engram del modelo upstream (total aproximado de 535 GB).
- GPU dedicada: el pack esta orientado a Apple Silicon; las metricas de fidelidad se midieron en 2x NVIDIA H200 pero la ejecucion prevista es con sushi en Mac.
- Opciones de despliegue: herramienta sushi (`sushi serve --model "$PWD"`); el autor ofrece formatos alternativos GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-2.7bpw y Basalt para otros entornos.
- Latencia y throughput: no disponibles; el streaming de los pesos FP8 Engram desde SSD condiciona el rendimiento.

## Comparativa con modelos similares

| Pack | Tamano | Residente | Licencia | Formato |
|---|---:|---:|---|---|
| Sushi-STQ-1.75bpw | 331,71 GB | 119,8 GiB | MIT | trellis STQ |
| Sushi-STQ-2.7bpw | No disponible | No disponible | MIT | trellis STQ |
| MLX-4bit | No disponible | No disponible | MIT | MLX |
| MLX-3bit | No disponible | No disponible | MIT | MLX |
| NVFP4 | No disponible | No disponible | MIT | NVFP4 |
| GGUF | No disponible | No disponible | MIT | GGUF |
| Basalt | No disponible | No disponible | MIT | No disponible |

Todas las variantes proceden del mismo modelo base (DeepSeek-V4.1-Flash-1214) y del mismo autor. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,75 bpw introduce divergencia respecto al modelo original: KL de 0,285 en WikiText-2 y 84,21% de acuerdo top-1, lo que puede degradar tareas sensibles a precision.
- Requiere hardware Apple Silicon con 128-192 GB de memoria unificada; no es ejecutable en GPUs de consumo convencionales ni en equipos con menos RAM.
- Necesita descargar 203,07 GB adicionales del modelo upstream y verificar los hashes SHA-256 antes de ejecutar; un error en este paso impide la ejecucion.
- El streaming de los pesos Engram desde SSD introduce dependencia del almacenamiento y puede aumentar la latencia.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni restricciones adicionales del modelo base en la informacion disponible.
- La licencia MIT permite uso comercial, pero el modelo base y los shards upstream deben verificarse por separado.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir tamano de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revision upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Herramienta sushi: https://github.com/beamivalice/sushi
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-sushi-stq-1.75bpw/
- Formato GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Formato NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Formato MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Formato MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Sushi-STQ-2.7bpw: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Formato Basalt: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organizacion DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
