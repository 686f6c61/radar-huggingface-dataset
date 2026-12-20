# Xylolabs/Qwen3-1.7B-MLX-4bit

## Resumen

Xylolabs/Qwen3-1.7B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3-1.7B, empaquetada en formato MLX para ejecucion nativa en Apple Silicon. El modelo base Qwen3-1.7B es un transformer de 1.700 millones de parametros desarrollado por Alibaba (equipo Qwen), orientado a generacion de texto, conversacion y razonamiento en un tamano apto para hardware de consumo. Xylolabs publica esta version cuantizada con calibracion Hessian OBS (4-bit) y evaluacion de divergencia KL frente a la referencia en BF16.

El resultado ocupa 0,990 GB en disco (por debajo de 4,5 bits por peso) y esta pensado para escenarios con memoria unificada limitada, como MacBook Air o Mac mini de 16 GB, donde permite mantener una ventana de contexto de 32K. La ficha se centra en esta variante cuantizada; los datos de arquitectura, entrenamiento y capacidades del modelo base no estan presentes en la informacion proporcionada y se marcan como no disponibles cuando corresponde.

La relevancia actual radica en que ofrece un checkpoint listo para `mlx_lm` con metricas de fidelidad publicadas (KL y acuerdo top-1) frente al modelo en BF16, lo que permite decidir entre las variantes de 3, 4, 6 y 8 bits segun la restriccion de memoria. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-1.7B); no se detalla en la informacion disponible |
| Parametros totales | 1.700 millones (Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (MLX, calibracion Hessian OBS, por debajo de 4,5 bpw); variantes hermanas en 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repo | 1,0 GB (peso del checkpoint 4-bit: 0,990 GB) |
| Modelo base | Qwen/Qwen3-1.7B (commit 70d244cc) |
| Libreria | mlx (ml-explore/mlx-lm) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna, los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base Qwen3-1.7B. Lo que si se detalla es el proceso de cuantizacion aplicado por Xylolabs: una cuantizacion a 4 bits en MLX con calibracion Hessian OBS (Optimal Brain Surgeon), evaluada mediante divergencia KL y acuerdo top-1 frente a la referencia en BF16 sobre WikiText-2, un conjunto de chat y prosa reservada.

La model card indica que esta variante queda por debajo de 4,5 bits por peso y esta orientada a configuraciones con memoria limitada. Se publica junto a variantes de 3, 6 y 8 bits del mismo modelo base, lo que permite comparar fidelidad y tamano. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion (pipeline tag: text-generation, conversational).
- Razonamiento y matematicas: capacidades propias del modelo base Qwen3-1.7B; no se detallan en la informacion disponible.
- Generacion de codigo: no se detalla en la informacion disponible.
- Tool calling / function calling: no se detalla en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no se detalla en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (etiquetas think): no se detalla en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm` en un MacBook Air o Mac mini de 16 GB manteniendo 32K de contexto, adecuado para prototipos de chat sin conexion a la nube.
- Generacion de texto en aplicaciones de escritorio para Apple Silicon: al ocupar 0,990 GB, se puede integrar en apps nativas macOS que necesiten un modelo embebido con licencia Apache 2.0.
- Clasificacion y resumen de documentos largos: la ventana de 32K permite procesar articulos o informes completos en una sola pasada en hardware de consumo.
- Evaluacion de cuantizacion en pipelines de investigacion: las metricas KL y top-1 publicadas permiten usar este checkpoint como referencia para comparar estrategias de cuantizacion (3, 4, 6 y 8 bits).
- Prototipado rapido de agentes y asistentes: el formato MLX y la integracion con `mlx_lm.generate` simplifican pruebas locales antes de desplegar en produccion.
- Generacion de codigo asistida en entornos de desarrollo locales: el modelo base Qwen3-1.7B esta orientado a tareas de codigo, aunque la informacion disponible no detalla benchmarks especificos para esta variante.
- Demostraciones y docencia: el tamano reducido y la licencia permisiva facilitan su uso en talleres y cursos sobre inferencia local en Apple Silicon.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia en BF16 publicadas en la model card (divergencia KL media y acuerdo top-1):

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0,990 | 0,095176 | 85,87% | 0,085936 | 87,73% | 0,095957 | 85,58% | 6/7 |
| Xylolabs MLX 8-bit | 1,828 | 0,003646 | 97,16% | 0,002889 | 97,57% | 0,003697 | 97,17% | - |
| Xylolabs MLX 6-bit | 1,504 | 0,005933 | 96,69% | 0,005041 | 96,99% | 0,006148 | 96,39% | 6/7 |
| Xylolabs MLX 3-bit | 0,749 | 0,379982 | 74,52% | 0,350496 | 76,42% | 0,388331 | 72,34% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 0,990 GB de pesos en 4 bits; el contexto de 32K anade memoria adicional no cuantificada en la informacion disponible.
- Hardware compatible: Apple Silicon exclusivamente (libreria MLX). La model card lista MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con memoria unificada de 16, 24, 36, 48, 64, 128 y 256 GB, todos con contexto de 32K.
- Cabe en GPU de consumo: si, en Apple Silicon con 16 GB o mas de memoria unificada. No es compatible con GPU NVIDIA/AMD mediante MLX.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Qwen3-1.7B-MLX-4bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,7B | 32K | 4-bit MLX (0,990 GB) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,7B | 32K | 8-bit MLX (1,828 GB) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-1.7B-MLX-6bit | 1,7B | 32K | 6-bit MLX (1,504 GB) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-1.7B-MLX-3bit | 1,7B | 32K | 3-bit MLX (0,749 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (BF16) | 1,7B | 32K | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por Xylolabs y al checkpoint original; no se dispone de datos de otros modelos de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la fidelidad respecto al BF16: KL de 0,095 y acuerdo top-1 en torno al 85-88%, frente a KL de 0,0036 y top-1 superior al 97% en la variante de 8 bits.
- La variante de 3 bits muestra una degradacion marcada (KL de 0,38 y top-1 en torno al 72-76%), por lo que no se recomienda para tareas sensibles a la precision.
- Exclusivo de Apple Silicon: no se puede ejecutar en GPU NVIDIA, AMD ni en CPU convencional mediante MLX.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a modelos de 1,7B.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; no se indican restricciones adicionales.
- Caveat para produccion: el checkpoint es una cuantizacion de terceros (Xylolabs) sobre el modelo base de Qwen; conviene validar el comportamiento en el dominio concreto antes de desplegar.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
