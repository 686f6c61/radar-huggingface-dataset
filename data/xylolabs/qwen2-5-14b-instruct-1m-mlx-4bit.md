# Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit

## Resumen

Qwen2.5-14B-Instruct-1M-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen2.5-14B-Instruct-1M de Alibaba Qwen, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo base es un transformer decoder-only de 14.000 millones de parametros con una ventana de contexto de hasta 1 millon de tokens, afinado para instrucciones y conversacion. Esta version reduce el peso del modelo a 8,54 GB mediante cuantizacion mixta de 4, 6 y 8 bits con calibracion OBS basada en el Hessiano.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 14B con contexto largo en equipos Apple con memoria unificada modesta (desde 16 GB), algo inviable con los pesos en BF16. El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y prosa reservada, lo que facilita evaluar la perdida de calidad introducida por la cuantizacion antes de desplegarlo.

La ficha se centra en la version cuantizada; los datos de arquitectura y entrenamiento del modelo base se describen a partir de lo que el autor y la informacion disponible permiten confirmar, marcando como "no disponible" cualquier dato no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado en formato MLX |
| Parametros totales | 14B (modelo base Qwen2.5-14B-Instruct-1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 1M tokens en el modelo base; en esta cuantizacion el autor documenta 8K en equipos de 16 GB y 32K en equipos de 24 GB o mas |
| Tipos de cuantizacion | 4-bit mixta (4/6/8-bit, affine g=64), con normas, escalas y sesgos en BF16; calibracion OBS (Hessian) |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5 soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |
| Tamano del repositorio | 8,5 GB |
| Libreria | mlx (mlx-lm) |
| Modelo base | Qwen/Qwen2.5-14B-Instruct-1M (commit 620fad32) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer decoder-only de la familia Qwen2 con 14.000 millones de parametros, afinado para seguir instrucciones y mantener conversaciones multi-turno. La variante "1M" amplia la ventana de contexto hasta 1 millon de tokens. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el afinado; esos datos figuran como no disponibles en esta ficha.

La aportacion de esta publicacion es la cuantizacion: Xylolabs aplica una cuantizacion mixta de 4, 6 y 8 bits con agrupacion affine de tamano 64 (g=64), manteniendo normas, escalas y sesgos en BF16, y calibra los pesos con OBS (Optimal Brain Surgeon) basado en el Hessiano. El resultado ocupa 8,54 GB y se evalua frente a la referencia BF16 midiendo divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada. El autor publica ademas una version de 8 bits (15,69 GB) como alternativa de mayor fidelidad.

## Capacidades

- Generacion de texto y conversacion multi-turno en el modelo base.
- Razonamiento y matematicas, segun las capacidades declaradas para Qwen2.5-Instruct.
- Generacion y comprension de codigo.
- Soporte de contexto largo: hasta 1M tokens en el modelo base; en esta cuantizacion el autor documenta ventanas practicas de 8K a 32K segun la memoria del equipo.
- Capacidades multilingues del modelo base (idiomas concretos no disponibles en la model card de la cuantizacion).
- Soporte de tool calling / function calling: no disponible en la informacion de esta ficha (depende del modelo base).
- Modo de razonamiento con etiquetas think: no disponible en la informacion de esta ficha.
- Ejecucion local en Apple Silicon mediante mlx-lm.

## Casos de uso

- Asistente local en portatil Apple: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air de 16 GB con contexto de 8K para tareas de redaccion y resumen sin conexion a la nube.
- Analisis de documentos largos en Mac Studio: con 128 GB de memoria unificada y ventanas de 32K documentadas, resumir informes o contratos extensos en local.
- Generacion de codigo en desarrollo local: usar el modelo como asistente de autocompletado y explicacion de codigo en un flujo de trabajo en Apple Silicon, aprovechando su capacitacion en codigo del modelo base.
- Prototipado de chatbots conversacionales: desplegar un asistente multi-turno en un Mac mini de 24 GB para pruebas internas antes de migrar a infraestructura de produccion.
- Evaluacion de cuantizacion en investigacion: comparar las metricas KL y top-1 publicadas frente a la version 8-bit y a la referencia BF16 para decidir el equilibrio entre memoria y fidelidad.
- Procesamiento por lotes de texto en local: generar resumenes, clasificaciones o extracciones sobre lotes de documentos sin coste de API, en equipos con 36-64 GB de memoria unificada.
- Educacion y demostraciones: mostrar en un aula o demo el funcionamiento de un LLM de 14B ejecutandose integramente en un portatil Apple.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K no estan disponibles en la informacion proporcionada).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 8,54 GB | 0,056638 | 90,77% | 0,019256 | 93,36% |
| Xylolabs MLX 8-bit | 15,69 GB | 0,001633 | 97,74% | 0,000921 | 98,21% |

La version 4-bit pierde aproximadamente 7 puntos de acuerdo top-1 en WikiText-2 respecto a la 8-bit, mientras que en prosa reservada la diferencia es de unos 4,8 puntos. El autor remite a BENCHMARKS.md para comparaciones completas con otras cuantizaciones.

## Requisitos de hardware

- Memoria unificada minima documentada: 16 GB (MacBook Air / Mac mini) con contexto de 8K.
- Memoria recomendada: 24 GB o mas (MacBook Pro / Mac mini) para contexto de 32K.
- Equipos documentados por el autor: MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra, desde 16 GB hasta 256 GB de memoria unificada.
- Tamano en disco: 8,5 GB de repositorio.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon y no se documenta soporte en GPU NVIDIA.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit | 14B | 1M en base; 8K-32K documentado en esta cuantizacion | MLX 4-bit (8,54 GB) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit | 14B | 1M en base | MLX 8-bit (15,69 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct-1M | 14B | 1M | BF16 safetensors | Apache 2.0 | Hugging Face |

La 4-bit es la opcion de menor huella de memoria (8,54 GB frente a 15,69 GB de la 8-bit), a costa de una mayor divergencia KL y menor acuerdo top-1. La version BF16 del modelo base ofrece la maxima fidelidad pero requiere mucha mas memoria y no esta optimizada para Apple Silicon.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida medible de calidad: KL de 0,0566 y top-1 de 90,77% en WikiText-2 frente a la referencia BF16; no es adecuada para tareas que exijan maxima fidelidad.
- El contexto practico documentado por el autor es de 8K a 32K segun la memoria del equipo, muy por debajo del 1M del modelo base; no debe asumirse la ventana completa en esta cuantizacion.
- Riesgo de alucinacion propio de los LLM de 14B; no hay datos especificos de evaluacion de alucinacion en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en esta ficha; deben evaluarse antes de uso en produccion.
- Idiomas soportados no disponibles en la model card de la cuantizacion; verificar contra la documentacion del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen2.5-14B-Instruct-1M.
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte documentado para GPU NVIDIA ni para servidores x86.
- El recuento de parametros del repositorio figura como no verificado; el tamano de 8,54 GB se toma de la tabla publicada por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: ./BENCHMARKS.md (referenciado en la model card)
