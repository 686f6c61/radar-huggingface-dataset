# Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit

## Resumen

Ministral-3-14B-Instruct-2512-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, publicada por Xylolabs. El objetivo es ofrecer una version del modelo de 14.000 millones de parametros optimizada para ejecucion en Apple Silicon mediante el framework MLX de Apple, reduciendo el peso de los pesos de aproximadamente 28 GB en BF16 a unos 7,82 GB en el repositorio cuantizado.

La cuantizacion emplea una mezcla de precisiones (4, 6 y 8 bits) con escalado affine de grupo 64 y normas, escalas y sesgos en BF16, lo que permite mantener una fidelidad relativamente alta respecto al modelo original: la divergencia KL media frente a la referencia BF16 es de 0,028965 en WikiText-2 y 0,023139 en prosa reservada, con una tasa de coincidencia top-1 del 91,38 % y 92,43 % respectivamente.

Es relevante porque permite ejecutar un modelo de 14B con ventana de contexto de 32K en equipos Apple con 16 GB de memoria unificada, algo inviable con los pesos en BF16. La licencia Apache 2.0 facilita su adopcion en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 3, segun etiqueta mistral3 del repositorio) |
| Parametros totales | 14B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit, 6-bit y 8-bit mixtos, affine con grupo de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 7,8 GB |
| Libreria | mlx |
| Modelo base | mistralai/Ministral-3-14B-Instruct-2512-BF16 (commit e4cc0348) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint BF16 de Ministral-3-14B-Instruct-2512 de Mistral AI. No se ha entrenado desde cero: Xylolabs aplica una cuantizacion OBS (Optimization-Based Quantization) con precisiones mixtas (4, 6 y 8 bits), escalado affine con grupo de 64 y parametros auxiliares (normas, escalas y sesgos) mantenidos en BF16. El proceso busca minimizar la divergencia respecto al modelo original, y la model card reporta metricas de fidelidad frente a la referencia BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO, ya que la model card del cuantizador no detalla el entrenamiento del modelo original. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en modo instruccion (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Ministral-3-14B-Instruct, aunque la model card no las detalla explicitamente.
- Ventana de contexto de 32K tokens, adecuada para conversaciones multi-turno y documentos largos.
- Ejecucion nativa en Apple Silicon mediante MLX (integracion con mlx-lm).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: ejecutable con `mlx_lm.generate` en equipos con 16 GB de memoria unificada, ideal para prototipado y uso personal sin depender de la nube.
- Procesamiento de documentos largos en portatiles Apple: la ventana de 32K permite resumir o extraer informacion de contratos, informes o articulos directamente en un MacBook Air o Mac mini de 16 GB.
- Generacion de codigo asistida en entornos de desarrollo locales: el modelo puede integrarse en editores o scripts de terminal en macOS aprovechando MLX, sin necesidad de GPU dedicada.
- Chatbots de atencion al cliente autoalojados en infraestructura Apple: para organizaciones con flota de Mac Studio o Mac mini, el modelo ofrece conversaciones multi-turno con contexto de 32K y licencia Apache 2.0 para uso comercial.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye metricas de divergencia KL y coincidencia top-1 frente a BF16, lo que lo convierte en un caso de estudio para comparar tecnicas de cuantizacion en modelos de 14B.
- Pipelines de generacion de texto por lotes en macOS: mediante scripts con mlx-lm se pueden procesar lotes de prompts para clasificacion, extraccion o resumen sin coste de API.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local, es adecuado para datos sensibles que no pueden salir de la maquina.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 7,82 GB | 0,028965 | 91,38 % | 0,023139 | 92,43 % |
| Xylolabs MLX 8-bit | 14,35 GB | 0,013054 | 95,48 % | 0,007901 | 96,58 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB en Apple Silicon (MacBook Air, Mac mini) para el modelo 4-bit con contexto de 32K, segun la tabla de hardware de la model card.
- Equipos compatibles segun la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada, todos con contexto de 32K.
- Tamano en disco: 7,8 GB para los pesos cuantizados.
- GPU: exclusivamente Apple Silicon (MLX); no se documenta soporte para GPU NVIDIA ni AMD en la informacion disponible.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), con guia de ejecucion en modelzoo.xylolabs.com; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Ministral-3-14B-Instruct-2512-MLX-4bit | 14B | 32K | 7,82 GB | Apache 2.0 | Hugging Face, MLX |
| Xylolabs Ministral-3-14B-Instruct-2512-MLX-8bit | 14B | 32K (no confirmado) | 14,35 GB | Apache 2.0 | Hugging Face, MLX |
| mistralai Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | no disponible | Apache 2.0 (segun modelo base) | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base presentes en la informacion; no se dispone de datos de rendimiento en tareas para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad respecto al BF16: coincidencia top-1 del 91,38 % en WikiText-2, lo que implica aproximadamente un 8,6 % de discrepancias en la prediccion del siguiente token.
- El modelo solo es ejecutable en Apple Silicon mediante MLX; no es directamente compatible con ecosistemas CUDA (vLLM, TGI, llama.cpp) sin conversion adicional.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion puede agravarlo ligeramente en tareas sensibles a la precision.
- Idiomas soportados no documentados en la model card; no se puede garantizar un rendimiento multilingue concreto.
- La model card no detalla capacidades de tool calling, agentes ni modo thinking; conviene verificar el comportamiento del modelo base antes de usarlo en esos escenarios.
- El recuento de parametros de 14B proviene del nombre del modelo y no ha sido verificado.
- Licencia Apache 2.0: permite uso comercial, pero deben cumplirse las condiciones de atribucion del modelo base de Mistral AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit
- Modelo base BF16: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Variante 8-bit de Xylolabs: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
