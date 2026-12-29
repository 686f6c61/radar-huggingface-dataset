# Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit

## Resumen

Ornith-1.5-35B-A3B-MLX-4bit es una cuantización en 4 bits del modelo Ornith-1.5-35B-A3B (desarrollado por ornith-ai) publicada por Xylolabs, empaquetada en formato MLX para su uso con `mlx-lm` y el servidor `oMLX`. El modelo base emplea una arquitectura mixta de expertos (`qwen3_5_moe`) con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño.

La cuantización ocupa 22,298 GB en disco y, según el publicador, coincide con el modelo BF16 en la elección del siguiente token un 92,0 % de las veces, con una divergencia KL media de 0,0415 frente a 0,1017 de la versión de 3 bits. Es relevante para desarrolladores que quieran ejecutar localmente un MoE de 35B en hardware Apple Silicon con 36 GB de memoria unificada y soportar contextos de hasta 32K, así como para quienes necesiten decodificación especulativa MTP.

El modelo base se distribuye bajo licencia MIT y este repositorio mantiene esa misma licencia, lo que facilita su uso comercial. La model card no documenta idiomas soportados ni datos de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `qwen3_5_moe` (transformer con mezcla de expertos) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre del modelo) |
| Longitud de contexto | 32K (con 36 GB de memoria unificada en Mac, según el publicador) |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bpw según el publicador); existen variantes 3-bit, 6-bit y 8-bit del mismo publicador |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors) |
| Tamaño en disco | 22,298 GB |
| Libreria | mlx / mlx-lm |

## Arquitectura y entrenamiento

El modelo base, ornith-ai/Ornith-1.5-35B-A3B, es un transformer con mezcla de expertos (MoE) del tipo `qwen3_5_moe`, con 35B parámetros totales y unos 3B activos por token. Esta relación de activación permite un coste computacional por token comparable al de un modelo denso de 3B, manteniendo la capacidad del conjunto de parámetros. La model card de esta cuantización no aporta detalles adicionales sobre la composición de los expertos, el número de capas ni la dimensión del modelo.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La cuantización en 4 bits fue generada por Xylolabs con su herramienta `tensix-bfp-gptq`, que produce pesos por debajo de 4,5 bpw. El repositorio incluye soporte para decodificación especulativa MTP (multi-token prediction) a través de `oMLX >= 0.8.6rc1` con `mtp_enabled = true`.

## Capacidades

- Generación de texto y conversación multirrusgo (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generación de código: no confirmado explícitamente en la model card, pero los modelos `qwen3_5_moe` suelen incluir estas capacidades; no disponible como dato verificado.
- Decodificación especulativa mediante MTP para reducir latencia (requiere `oMLX >= 0.8.6rc1`).
- Soporte multilingüe: no disponible.
- Tool calling / function calling: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Ejecución local en portátiles Apple Silicon: con 22,298 GB de pesos, es viable en Macs con 32 GB o más de memoria unificada mediante `mlx-lm`, lo que permite trabajar sin GPU dedicada para tareas de desarrollo e investigación.
- Asistencia de código en un IDE local: el modelo activa solo 3B parámetros por token, por lo que la generación de autocompletado y explicaciones de código en local resulta económica en tiempo por token y no requiere conexión externa.
- Potenciación de un agente de código: el prompt de "quickstart with agents" del publicador permite que un agente de programación instale y ejecute el modelo con `mlx-lm`, integrándolo en flujos automatizados de desarrollo.
- Aplicaciones de chat con ventana de 32K: en un Mac de 36 GB, el contexto de 32K permite mantener conversaciones largas o procesar documentos extensos divididos en varios turnos.
- Prototipado de investigación sobre cuantización: los benchmarks KL y Top-1 frente a BF16 publicados por Xylolabs permiten validar experimentalmente el efecto de 4 bits sobre la salida de un MoE de 35B.
- Inferencia en servidor local con `oMLX`: el uso de `omlx serve --model-dir` y la decodificación MTP permiten servir el modelo a aplicaciones locales con menor latencia que sin especulación.
- Evaluación comparativa de cuantizaciones: al existir variantes 3, 4, 6 y 8 bits del mismo publicador, se puede medir la relación entre tamaño (17,6 a 37,7 GB) y fidelidad (KL de 0,1017 a 0,0173) para elegir el punto de operación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. El publicador sí publica métricas de fidelidad de la cuantización frente al modelo BF16:

| Pesos | Tamaño (GB) | KL medio | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 17,601 | 0,1017 | 87,4 % |
| Xylolabs MLX 4-bit (este repo) | 22,298 | 0,0415 | 92,0 % |
| ornith-ai MLX 6-bit | 28,169 | 0,0296 | 93,0 % |
| Xylolabs MLX 6-bit | 29,074 | 0,0215 | 94,1 % |
| Xylolabs MLX 8-bit | 37,734 | 0,0173 | 94,7 % |

KL mide la divergencia respecto a BF16 sobre WikiText-2, chat y texto reservado (menor es mejor); Top-1 es la frecuencia con la que ambos modelos eligen el mismo token.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 22,298 GB; con 36 GB de memoria unificada en un Mac se puede ejecutar un contexto de 32K, según el publicador.
- GPU recomendadas: Apple Silicon con memoria unificada (plataforma MLX). No hay datos para GPU NVIDIA u otras.
- ¿Cabe en consumer GPU? No disponible para GPUs de consumo tipo RTX 4090: esta cuantización es MLX y no está pensada para CUDA; requeriría una conversión a otro formato.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`) y servidor `oMLX >= 0.8.6rc1` (`omlx serve --model-dir`). No se mencionan vLLM, llama.cpp ni TGI para este repositorio.
- Latencia y throughput: no disponibles; el publicador destaca la decodificación especulativa MTP como mecanismo para reducir latencia, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Fidelidad (Top-1 vs BF16) |
|---|---|---|---|---|---|
| Xylolabs Ornith-1.5-35B-A3B MLX 4-bit | 35B (3B activos) | 32K en 36 GB | MIT | MLX | 92,0 % |
| Xylolabs Ornith-1.5-35B-A3B MLX 3-bit | 35B (3B activos) | no disponible | MIT | MLX | 87,4 % |
| ornith-ai Ornith-1.5-35B-A3B MLX 6-bit | 35B (3B activos) | no disponible | no disponible (base: MIT) | MLX | 93,0 % |
| Xylolabs Ornith-1.5-35B-A3B MLX 8-bit | 35B (3B activos) | no disponible | MIT | MLX | 94,7 % |

No se dispone de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: coincide con BF16 en el 92,0 % de los tokens, con KL medio de 0,0415, por lo que puede divergir en tareas sensibles.
- Los datos del modelo base (idiomas, dataset de entrenamiento, alineamiento) no están documentados en esta model card; los idiomas soportados figuran como no disponibles.
- Solo formato MLX: no es ejecutable directamente en CUDA ni en llama.cpp sin reconversión.
- El recuento de parámetros del repositorio no ha sido verificado y los tamaños de 35B/3B proceden del nombre del modelo; conviene validar el tamaño real en producción.
- La decodificación especulativa MTP requiere `oMLX >= 0.8.6rc1`; en versiones anteriores no está disponible.
- La licencia MIT del repositorio no exime de comprobar las condiciones del modelo base `ornith-ai/Ornith-1.5-35B-A3B`, cuyo fichero de licencia no se detalla aquí.
- Riesgo de alucinación: no documentado específicamente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 3-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantización: [BENCHMARKS.md](./BENCHMARKS.md)
