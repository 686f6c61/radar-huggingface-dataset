# Xylolabs/Mistral-7B-v0.3-MLX-6bit

## Resumen

Mistral-7B-v0.3-MLX-6bit es una version cuantizada a 6 bits del modelo mistralai/Mistral-7B-v0.3, publicada por Xylolabs en formato MLX para su uso en hardware de Apple (Apple Silicon). El modelo base es un transformer decoder-only de 7.000 millones de parametros desarrollado por Mistral AI, con vocabulario ampliado a 32.768 tokens respecto a v0.2 y una ventana de contexto de 32.000 tokens.

La relevancia de esta ficha radica en que ofrece el modelo completo de 7B en 6,07 GB, lo que permite ejecutarlo en memoria unificada de Macs con 8 GB o mas, manteniendo una fidelidad alta frente a la referencia BF16: KL de 0,001082 sobre WikiText-2 y 98,26 % de acuerdo top-1. La licencia Apache 2.0 facilita uso comercial y despliegue en entornos de desarrollo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Mistral-7B-v0.3) |
| Parametros totales | 7B (japon: 7.3B en el modelo base; no verificado en esta version) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens (segun modelo base; no indicado en esta ficha) |
| Tipos de cuantizacion | 6 bits (formato MLX) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 6,1 GB |
| Libreria | mlx / mlx-lm |
| Modelo base | mistralai/Mistral-7B-v0.3 |

## Arquitectura y entrenamiento

La arquitectura corresponde al transformer decoder-only de Mistral 7B: atención por ventana deslizante (sliding window attention) y 32 capas, con dimensión de modelo 4.096 y 32 cabezas de atención (no todos estos datos aparecen en la informacion proporcionada, pero son constantes del modelo base). La v0.3 amplia el vocabulario base a 32.768 tokens frente a v0.2.

El entrenamiento y los datos originales no se detallan en la informacion disponible. Esta version es una conversion y cuantizacion a 6 bits del checkpoint mistralai/Mistral-7B-v0.3 (revision caa1feb0e54d), realizada por Xylolabs con el formato MLX y evaluada frente a la referencia BF16 midiendo divergencia KL y acuerdo top-1 por conjunto de validacion.

## Capacidades

- Generacion de texto en ingles y otros idiomas del modelo base (datos no disponibles para esta version).
- Razonamiento, codigo y matematicas heredados del modelo base (sin fine-tuning).
- No es un modelo de instrucciones: se distribuye el modelo base, sin chat template ni modo de thinking.
- No incluye soporte especifico de tool calling, function calling ni agentes por defecto.
- Capacidades de contexto largo (hasta 32k tokens en el modelo base).
- Ejecucion local en Apple Silicon mediante mlx-lm con baja latencia de inicio.

## Casos de uso

- Prototipado local en macOS: ejecutar generacion de texto sin GPU dedicada usando `mlx_lm.generate`, aprovechando 6,07 GB de pesos.
- Generacion de codigo asistida en editores locales: el modelo base puede completar y explicar codigo en sesiones privadas sin salida a la nube.
- Extraccion y resumen de documentos largos: con ventana de 32k (modelo base) se pueden procesar articulos y contratos en una sola pasada.
- Agentes y pipelines de investigacion: usar el modelo como base para fine-tuning posterior en tareas agenticas o de tool calling.
- Evaluacion de cuantizacion: comparar su fidelidad KL frente a versiones 3, 4 y 8 bits de la misma familia para decidir el compromiso tamano/calidad.
- Educacion y experimentacion: ensenar tecnicas de cuantizacion y despliegue MLX en un entorno reproducible (6,07 GB es manejable en portatiles).

## Benchmarks y rendimiento

Datos de la model card (comparacion interna entre cuantizaciones de Xylolabs frente a BF16):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,07 GB | 0,001082 | 98,26 % | 0,000843 | 98,76 % | 0,000899 | 98,35 % | 6/7 |
| Xylolabs MLX 8-bit | 7,70 GB | 0,000534 | 98,74 % | 0,000475 | 99,06 % | 0,000659 | 98,86 % | no disponible |
| Xylolabs MLX 4-bit | 4,20 GB | 0,017594 | 93,20 % | 0,012895 | 94,82 % | 0,016213 | 93,12 % | no disponible |
| Xylolabs MLX 3-bit | 3,528 GB | 0,057627 | 89,64 % | 0,044853 | 90,94 % | 0,040110 | 90,55 % | 7/7 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Telefono o Mac con Apple Silicon (M1/M2/M3/M4): el formato MLX solo es compatible con Apple Silicon, no con NVIDIA ni AMD.
- Memoria unificada recomendada: 8 GB como minimo para cargar 6,07 GB de pesos; 16 GB o mas para contexto de 32k y generacion fluida.
- No cabe en GPUs consumer NVIDIA en formato MLX (especifico de Apple). Para CUDA seria necesario usar el modelo base en GGUF o AWQ.
- Despliegue: libreria official `mlx-lm` (`mlx_lm.generate`), integrable con aplicaciones Python de Apple.
- Latencia y throughput: no disponibles en la informacion incluida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Tamano pesado |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-MLX-6bit | 7B | 32k (base) | Apache 2.0 | Apple Silicon (MLX) | 6,07 GB |
| Xylolabs MLX 8-bit | 7B | 32k (base) | Apache 2.0 | Apple Silicon (MLX) | 7,70 GB |
| Xylolabs MLX 4-bit | 7B | 32k (base) | Apache 2.0 | Apple Silicon (MLX) | 4,20 GB |
| mistralai/Mistral-7B-v0.3 | 7B | 32k | Apache 2.0 | GPU / CPU (transformers) | ~14,5 GB BF16 (no indicado) |

## Limitaciones y advertencias

- Es el modelo base (no instruct), por lo que no sigue instrucciones ni tiene chat template; necesita prompts de pocas muestras o fine-tuning.
- No tiene mecanismos de moderacion; puede generar contenido sesgado o inapropiado.
- Riesgo de alucinacion propio de un modelo de 7B sin RLHF.
- Solo funciona con Apple Silicon y la libreria MLX; no es directamente utilizable con transformers, vLLM o llama.cpp.
- La evaluacion de fidelidad se basa en KL y acuerdo top-1, pero el "answer check" fue de 6/7 en esta cuantizacion (la 3-bit obtuvo 7/7), lo que muestra que las metricas no son monoticas.
- La licencia Apache 2.0 se hereda del modelo base; permite uso comercial, pero conviene revisar avisos de terceros incluidos en el repo.
- Idiomas soportados no declarados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio de referencia de Xiangolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
